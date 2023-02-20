import logging

from pyspark.sql.functions import col, lit, udf
from pyspark.sql.types import BooleanType

from common.constants import Constants
from common.recipe_exception import ISODurationParserException, DataValidationException
from common.utils import Utils


class RecipeDataValidation:

    @staticmethod
    @udf(returnType=BooleanType())
    def is_valid_iso_duration(duration):

        try:

            Utils.iso_duration_to_minutes(duration)
            return True

        except ISODurationParserException as _:

            return False

    @staticmethod
    def validate_ios_duration_column(recipes, column_name):

        valid_records = recipes.filter(
            (col(column_name).isNotNull())
            & (col(column_name) != lit(''))
            & (RecipeDataValidation.is_valid_iso_duration(column_name))
        )

        invalid_records = recipes.filter(
            (col(column_name).isNull())
            | (col(column_name) == lit(''))
            | (~RecipeDataValidation.is_valid_iso_duration(col(column_name)))
        ).withColumn(
            Constants.COLUM_RECORD_INVALIDATION_REASON,
            lit(f"Invalid value of {column_name}")
        )

        return valid_records, invalid_records

    @staticmethod
    def validate(recipes):

        try:

            logging.info("Applying validation on the data.")

            logging.debug(f"Validating '{Constants.COLUM_COOK_TIME}' column.")

            cook_time_valid_recipes, cook_time_invalid_recipes = RecipeDataValidation \
                .validate_ios_duration_column(recipes, Constants.COLUM_COOK_TIME)

            logging.debug(f"Validation of '{Constants.COLUM_COOK_TIME}' column completed.")

            logging.debug(f"Validating '{Constants.COLUM_PREP_TIME}' column.")

            prep_time_valid_recipes, prep_time_invalid_recipes = RecipeDataValidation \
                .validate_ios_duration_column(cook_time_valid_recipes, Constants.COLUM_PREP_TIME)

            logging.debug(f"Validation of '{Constants.COLUM_PREP_TIME}' column completed.")

            valid_recipes = prep_time_valid_recipes
            invalid_recipes = cook_time_invalid_recipes.union(prep_time_invalid_recipes)

            logging.debug(f"Found {valid_recipes.count()} valid recipes.")
            logging.debug(f"Found {invalid_recipes.count()} invalid recipes.")

            logging.info("Data validation completed.")

            return valid_recipes, invalid_recipes

        except Exception as error:

            raise DataValidationException(error)
