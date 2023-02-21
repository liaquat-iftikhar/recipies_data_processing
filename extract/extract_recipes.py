import json
import logging
from typing import Iterator

import pyspark.sql.types as st

from abc import ABC, abstractmethod

from pyspark.sql import SparkSession, DataFrame
from pyspark.sql.functions import col, lower

from common.constants import Constants
from common.recipe_exception import RecipesExtractionException
from common.utils import Utils


class ExtractRecipes(ABC):
    """
    Parent class of datasource from where data needs to be extracted.

    Child classes needs to override the method that tells which files needs to be extracted.
    """

    def __init__(self, spark_session: SparkSession, schema_path: str):
        self._spark_session = spark_session
        self._source_path = self._spark_session.sparkContext.getConf().get(Constants.SOURCE_PATH)
        self._source_file_extension = self._spark_session.sparkContext.getConf().get(Constants.SOURCE_FILE_EXTENSION)
        self._schema_path = schema_path

        logging.debug(f"Source path from config is '{self._source_path}'.")
        logging.debug(f"Schema file path is '{self._schema_path}'.")

    def _read_schema(self) -> st.StructType:
        """
        A utility function which will read the schema of data present in data source.

        :return: The schema of the data.
        """

        schema_path = Utils.get_absolute_path(self._schema_path)

        with open(schema_path, 'r') as schema_file:
            schema_dict = json.load(schema_file)
            schema = st.StructType.fromJson(schema_dict)

        return schema

    def extract(self) -> DataFrame:
        """
        The function responsible for extracting the data from the source.

        :return: Dataframe containing the desired data.

        :raise: RecipesExtractionException if anything went wrong while retrieving the source data.
        """

        try:

            logging.info("Getting the list of files to be processed.")
            source_files = self.get_files()
            logging.debug(f"Source files are {source_files}]")

            logging.info(f"Reading the Schema of the recipe.")
            schema = self._read_schema()
            logging.debug(f"Schema of the recipe is {schema}]")

            # Applying the filter here will use push down predicate functionality of datasource which leads to less
            # network communication and make our applications' performance better.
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
    def get_files(self) -> Iterator[str]:
        """
        Function's definition will vary based on data source, so it'll be provided by the child classes itself.

        :return: The list of files path that need to extract.
        """
        pass
