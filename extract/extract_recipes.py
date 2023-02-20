import json
import logging
import pyspark.sql.types as st

from abc import ABC, abstractmethod

from pyspark.sql.functions import col, lower

from common.constants import Constants
from common.recipe_exception import RecipesExtractionException
from common.utils import Utils


class ExtractRecipes(ABC):

    def __init__(self, spark_session, schema_path):
        self._spark_session = spark_session
        self._source_path = self._spark_session.sparkContext.getConf().get(Constants.SOURCE_PATH)
        self._source_file_extension = self._spark_session.sparkContext.getConf().get(Constants.SOURCE_FILE_EXTENSION)
        self._schema_path = schema_path

        logging.debug(f"Source path from config is '{self._source_path}'.")
        logging.debug(f"Schema file path is '{self._schema_path}'.")

    def _read_schema(self):

        schema_path = Utils.get_absolute_path(self._schema_path)

        with open(schema_path, 'r') as schema_file:
            schema_dict = json.load(schema_file)
            schema = st.StructType.fromJson(schema_dict)

        return schema

    def extract(self):

        try:

            logging.info("Getting the list of files to be processed.")
            source_files = self.get_files()
            logging.debug(f"Source files are {source_files}]")

            logging.info(f"Reading the Schema of the recipe.")
            schema = self._read_schema()
            logging.debug(f"Schema of the recipe is {schema}]")

            recipes = self._spark_session\
                .read\
                .schema(schema)\
                .json(source_files)\
                .filter(lower(col(Constants.COLUM_INGREDIENTS)).contains(Constants.BEEF))

            logging.debug(f"Total number of recipes are {recipes.count()}.")

            return recipes

        except Exception as e:
            raise RecipesExtractionException(e)

    @abstractmethod
    def get_files(self):
        pass
