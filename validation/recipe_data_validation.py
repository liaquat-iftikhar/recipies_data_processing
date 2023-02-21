import logging

from pyspark.sql import DataFrame
from pyspark.sql.functions import col, lit

from common.constants import Constants
from common.recipe_exception import DataValidationException
from common.recipes_udf import RecipesUDF


class RecipeDataValidation:
    """
    The class will be responsible for applying data validation checks on recipe data.
    """

    @staticmethod
    def validate_iso_duration_column(recipes: DataFrame, column_name: str) -> (DataFrame, DataFrame):
        """
        This function will filter out records having invalid iso duration specified.

        :param recipes: A dataframe containing recipes data.
        :param column_name: The name of ISO duration column.

        :return: A tuple with first value pointing to valid recipes after applying the check and the second value point
                 to recipes having invalid ISO duration column.
        """

        valid_records = recipes.filter(
            (col(column_name).isNotNull())
            & (col(column_name) != lit(''))
            & (RecipesUDF.is_valid_iso_duration(col(column_name)))
        )

        invalid_records = recipes.filter(
            (col(column_name).isNull())
            | (col(column_name) == lit(''))
            | (~RecipesUDF.is_valid_iso_duration(col(column_name)))
        ).withColumn(
            Constants.COLUM_RECORD_INVALIDATION_REASON,
            lit(f"Invalid value of {column_name}")                    # Adding the reason of failure.
        )

        return valid_records, invalid_records

    @staticmethod
    def validate(recipes: DataFrame) -> (DataFrame, DataFrame):
        """
        This function will apply all the validation checks to columns that needs to be validated.

        :param recipes: A dataframe containing recipes data.

        :return: A tuple with first value pointing to valid recipes after applying the check and the second value point
                 to recipes having invalid ISO duration column.

        :raise: DataValidationException if anything went wrong while validating the data.
        """

        try:

            logging.debug(f"Validating '{Constants.COLUM_COOK_TIME}' column.")

            cook_time_valid_recipes, cook_time_invalid_recipes = RecipeDataValidation \
                .validate_iso_duration_column(recipes, Constants.COLUM_COOK_TIME)

            logging.debug(f"Validation of '{Constants.COLUM_COOK_TIME}' column completed.")

            logging.debug(f"Validating '{Constants.COLUM_PREP_TIME}' column.")

            prep_time_valid_recipes, prep_time_invalid_recipes = RecipeDataValidation \
                .validate_iso_duration_column(cook_time_valid_recipes, Constants.COLUM_PREP_TIME)

            logging.debug(f"Validation of '{Constants.COLUM_PREP_TIME}' column completed.")

            valid_recipes = prep_time_valid_recipes
            invalid_recipes = cook_time_invalid_recipes.union(prep_time_invalid_recipes)

            logging.debug(f"Found {valid_recipes.count()} valid recipes.")
            logging.debug(f"Found {invalid_recipes.count()} invalid recipes.")

            return valid_recipes, invalid_recipes

        except Exception as error:

            raise DataValidationException(error)
