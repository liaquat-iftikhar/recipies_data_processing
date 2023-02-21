import logging

from pyspark.sql import SparkSession, DataFrame

from common.constants import Constants
from extract.extract_recipes_from_local import ExtractRecipesFromLocal
from extract.extract_recipes_from_s3 import ExtractRecipesFromS3


class DataExtractor:
    """
    A class that will be responsible for extracting data from configuration specified source.
    """

    @staticmethod
    def extract(spark_session: SparkSession, schema_path: str) -> DataFrame:
        """
        Function will be responsible for extracting the data from configuration specified location.

        :param spark_session: The entry point to spark functionally.
        :param schema_path: The path of schema of the data source.

        :return: Dataframe containing the data from source.
        """

        path = spark_session.sparkContext.getConf().get(Constants.SOURCE_PATH)

        # If path starts with s3 then it means the data needs to be retrieved from S3 otherwise we need to retrieve it
        # from local.
        if path.startswith(Constants.S3):
            logging.debug("Extracting the recipes data from S3...")
            recipes = ExtractRecipesFromS3(spark_session, schema_path).extract()
        else:
            logging.debug("Extracting the recipes data from local...")
            recipes = ExtractRecipesFromLocal(spark_session, schema_path).extract()

        return recipes
