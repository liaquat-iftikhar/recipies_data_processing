import os
import unittest

from pyspark.sql.functions import col, lit
from pyspark.sql.types import StructField, StructType, StringType

from common.constants import Constants
from common.spark_session_builder import SparkSessionBuilder

from transform.average_cooking_time import AverageCookingTime


class AverageCookingTimeTest(unittest.TestCase):
    """
    This class will be responsible for testing AverageCookingTime script.
    """

    @classmethod
    def setUpClass(cls):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        test_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
        cls.app_config_path = os.path.join(test_dir, "config\\application_conf.ini")
        cls.schema_file_path = os.path.join(test_dir, "config\\schema.json.ini")
        cls.spark = SparkSessionBuilder(cls.app_config_path).build()

    def test_recipes_with_hard_difficulty_level(self):
        """
        This test is to check if the class can determine recipes with hard difficulty level.
        """

        schema = StructType([
            StructField(Constants.COLUM_COOK_TIME, StringType(), True),
            StructField(Constants.COLUM_PREP_TIME, StringType(), True),
        ])

        data = [("PT120M", "PT60M")]

        recipes = self.spark.createDataFrame(data, schema)

        result = AverageCookingTime(recipes).calculate()

        filtered_recipes = result.filter(
            (col(Constants.COLUM_DIFFICULTY) == lit(Constants.LEVEL_HARD))
            & (col(Constants.COLUM_AVG_TOTAL_COOKING_TIME) == lit(90.0))
        ).count()

        self.assertEqual(filtered_recipes, 1)

    def test_recipes_with_medium_difficulty_level(self):
        """
        This test is to check if the class can determine recipes with medium difficulty level.
        """

        schema = StructType([
            StructField(Constants.COLUM_COOK_TIME, StringType(), True),
            StructField(Constants.COLUM_PREP_TIME, StringType(), True),
        ])

        data = [("PT12M", "PT18M"), ("PT25M", "PT35M"), ("PT21M", "PT15M")]

        recipes = self.spark.createDataFrame(data, schema)

        result = AverageCookingTime(recipes).calculate()

        filtered_recipes = result.filter(
            (col(Constants.COLUM_DIFFICULTY) == lit(Constants.LEVEL_MEDIUM))
            & (col(Constants.COLUM_AVG_TOTAL_COOKING_TIME).isin([15.0, 30.0, 18.0]))
        ).count()

        self.assertEqual(filtered_recipes, 3)

    def test_recipes_with_easy_difficulty_level(self):
        """
        This test is to check if the class can determine recipes with easy difficulty level.
        """

        schema = StructType([
            StructField(Constants.COLUM_COOK_TIME, StringType(), True),
            StructField(Constants.COLUM_PREP_TIME, StringType(), True),
        ])

        data = [("PT3M", "PT5M"), ("PT10M", "PT04M"), ("PT15M", "PT13M")]

        recipes = self.spark.createDataFrame(data, schema)

        result = AverageCookingTime(recipes).calculate()

        filtered_recipes = result.filter(
            (col(Constants.COLUM_DIFFICULTY) == lit(Constants.LEVEL_EASY))
            & (col(Constants.COLUM_AVG_TOTAL_COOKING_TIME).isin([4.0, 7.0, 14.0]))
        ).count()

        self.assertEqual(filtered_recipes, 3)

    @classmethod
    def tearDownClass(cls):
        cls.spark.stop()


if __name__ == '__main__':
    unittest.main()
