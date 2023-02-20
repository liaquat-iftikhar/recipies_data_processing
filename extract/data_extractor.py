import logging

from common.constants import Constants
from extract.extract_recipes_from_local import ExtractRecipesFromLocal
from extract.extract_recipes_from_s3 import ExtractRecipesFromS3


class DataExtractor:

    @staticmethod
    def extract(spark_session, schema_path):

        path = spark_session.sparkContext.getConf().get(Constants.SOURCE_PATH)

        if path.startswith(Constants.S3):
            logging.debug("Extracting the recipes data from S3...")
            recipes = ExtractRecipesFromS3(spark_session, schema_path).extract()
        else:
            logging.debug("Extracting the recipes data from local...")
            recipes = ExtractRecipesFromLocal(spark_session, schema_path).extract()

        return recipes
