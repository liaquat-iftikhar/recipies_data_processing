import os
import unittest

from pyspark.sql.types import StringType

from common.constants import Constants
from common.spark_session_builder import SparkSessionBuilder

from validation.recipe_data_validation import RecipeDataValidation


class RecipeDataValidationTest(unittest.TestCase):
    """
    The class is responsible for testing RecipeDataValidation script.
    """

    @classmethod
    def setUpClass(cls):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        test_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
        cls.app_config_path = os.path.join(test_dir, "config\\application_conf.ini")
        cls.spark = SparkSessionBuilder(cls.app_config_path).build()

    def test_validate_iso_duration_column_all_valid(self):
        """
        This class is responsible for testing validate_iso_duration_column in case of all the durations specified
        are valid.
        """

        input_data = ["PT01H", "PT11H", "PT190M", "PT01M", "PT0H"]

        recipes_rdd = self.spark.sparkContext.parallelize(input_data)

        recipes = self.spark.createDataFrame(recipes_rdd, StringType()).toDF(Constants.COLUM_COOK_TIME)

        valid_recipes, invalid_recipes = RecipeDataValidation.validate_iso_duration_column(
            recipes, Constants.COLUM_COOK_TIME)

        self.assertEqual(invalid_recipes.count(), 0)
        self.assertEqual(valid_recipes.count(), 5)

    def test_validate_iso_duration_column_some_valid(self):
        """
        This class is responsible for testing validate_iso_duration_column in case some durations are valid and others
        not.
        """

        input_data = ["PT01H", "PT11H", "PT190M", "MS10", "T0H"]

        recipes_rdd = self.spark.sparkContext.parallelize(input_data)

        recipes = self.spark.createDataFrame(recipes_rdd, StringType()).toDF(Constants.COLUM_COOK_TIME)

        valid_recipes, invalid_recipes = RecipeDataValidation.validate_iso_duration_column(
            recipes, Constants.COLUM_COOK_TIME)

        self.assertEqual(invalid_recipes.count(), 2)
        self.assertEqual(valid_recipes.count(), 3)

    def test_validate_iso_duration_column_some_empty(self):
        """
        This class is responsible for testing validate_iso_duration_column in case some durations are empty and others
        not.
        """

        input_data = ["PT01H", "PT11H", "", "", ""]

        recipes_rdd = self.spark.sparkContext.parallelize(input_data)

        recipes = self.spark.createDataFrame(recipes_rdd, StringType()).toDF(Constants.COLUM_COOK_TIME)

        valid_recipes, invalid_recipes = RecipeDataValidation.validate_iso_duration_column(
            recipes, Constants.COLUM_COOK_TIME)

        self.assertEqual(invalid_recipes.count(), 3)
        self.assertEqual(valid_recipes.count(), 2)

    def test_validate_iso_duration_column_some_null(self):
        """
        This class is responsible for testing validate_iso_duration_column in case some durations are having null values
        , some have invalid values and some have valid values.
        """

        input_data = [None, "PT11H", None, "MS10", "T0H"]

        recipes_rdd = self.spark.sparkContext.parallelize(input_data)

        recipes = self.spark.createDataFrame(recipes_rdd, StringType()).toDF(Constants.COLUM_COOK_TIME)

        valid_recipes, invalid_recipes = RecipeDataValidation.validate_iso_duration_column(
            recipes, Constants.COLUM_COOK_TIME)

        self.assertEqual(invalid_recipes.count(), 4)
        self.assertEqual(valid_recipes.count(), 1)

    @classmethod
    def tearDownClass(cls):
        cls.spark.stop()


if __name__ == '__main__':
    unittest.main()
