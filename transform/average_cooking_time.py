import logging

from pyspark.sql import DataFrame
from pyspark.sql.functions import col, when, lit

from common.constants import Constants
from common.recipe_exception import AverageCookingTimeCalculationException
from common.recipes_udf import RecipesUDF


class AverageCookingTime:
    """
    The class will be responsible for determining the total average cooking time of recipes and their respective
    difficulty level.
    """

    def __init__(self, recipes: DataFrame):
        self.__recipes = recipes
        self.__transformed_recipes = recipes

    def __parse_iso_durations(self) -> None:
        """
        A utility function that'll parse the ISO duration columns and replace it with respective number of minutes.
        """

        logging.debug("Parsing the ISO duration columns and replacing it with number of minutes.")

        self.__transformed_recipes = self.__transformed_recipes.withColumn(
            Constants.COLUM_COOK_TIME,
            RecipesUDF.iso_duration_to_minutes_udf(col(Constants.COLUM_COOK_TIME))
        ).withColumn(
            Constants.COLUM_PREP_TIME,
            RecipesUDF.iso_duration_to_minutes_udf(col(Constants.COLUM_PREP_TIME))
        )

        logging.debug("ISO duration parsed successfully.")

    def __calculate_total_cooking_time(self) -> None:
        f"""
        A utility function to add a new column {Constants.COLUM_TOTAL_COOKING_TIME} to transformed recipes dataframe.
        """

        logging.debug("Calculating the total cooking time of the recipes in minutes.")

        self.__transformed_recipes = self.__transformed_recipes.withColumn(
            Constants.COLUM_TOTAL_COOKING_TIME,
            (col(Constants.COLUM_COOK_TIME) + col(Constants.COLUM_PREP_TIME))
        )

        logging.debug("Total cooking time calculation completed successfully.")

    def __find_difficulty_level(self) -> None:
        f"""
        A utility function for finding the difficulty level of the recipes based on total cooking time. It's going to
        add a new column {Constants.COLUM_DIFFICULTY} in the transformed recipes dataframe.
        """

        logging.debug("Finding the difficulty level of the recipes based on total cooking time.")

        self.__transformed_recipes = self.__transformed_recipes.withColumn(
            Constants.COLUM_DIFFICULTY,
            when(
                col(Constants.COLUM_TOTAL_COOKING_TIME) < 30,
                lit(Constants.LEVEL_EASY)
            ).when(
                (col(Constants.COLUM_TOTAL_COOKING_TIME) >= 30) & (col(Constants.COLUM_TOTAL_COOKING_TIME) <= 60),
                lit(Constants.LEVEL_MEDIUM))
            .otherwise(
                lit(Constants.LEVEL_HARD)
            )
        )

        logging.debug("Difficulty level of the recipes determined successfully.")

    def calculate(self) -> DataFrame:
        f"""
        Function visible to the outside class for determining the total average cooking time of recipes and their
        respective difficulty level.
        
        :return: Dataframe containing {Constants.COLUM_DIFFICULTY} and {Constants.COLUM_AVG_TOTAL_COOKING_TIME} columns.
        
        :raise: AverageCookingTimeCalculationException if anything goes wrong while performing the calculation.
        """
        try:

            self.__parse_iso_durations()
            self.__calculate_total_cooking_time()
            self.__find_difficulty_level()

            return self.__transformed_recipes.sort(col(Constants.COLUM_TOTAL_COOKING_TIME).desc()).select(
                col(Constants.COLUM_DIFFICULTY),
                (col(Constants.COLUM_TOTAL_COOKING_TIME) / 2).alias(Constants.COLUM_AVG_TOTAL_COOKING_TIME)
            )

        except Exception as error:

            raise AverageCookingTimeCalculationException(error)
