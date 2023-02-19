import logging
import os

from common.constants import Constants
from common.recipe_exception import RecipesWriterException


class RecipesWriter:

    def __init__(self, spark_session, recipes):

        self.__spark_session = spark_session
        self._recipes = recipes
        self.__path = self.__spark_session.sparkContext.getConf().get(Constants.SINK_PATH)
        self.__format = self.__spark_session.sparkContext.getConf().get(Constants.SINK_FILE_FORMAT)
        self.__mode = self.__spark_session.sparkContext.getConf().get(Constants.SINK_WRITE_MODE)

        logging.debug(f"Writing data to '{self.__path}'")
        logging.debug(f"'{self.__format}' format is used to writing the data.")
        logging.debug(f"'{self.__mode}' mode is used for writing the data.")

    def __absolute_file_path(self):

        destination_path = self.__path
        if not self.__path.startswith("s3://"):
            destination_path = os.path.abspath(destination_path)

        return destination_path

    def load(self):

        try:

            logging.info("Starting writing the data to sink.")
            self._recipes.write.format(self.__format).mode(self.__mode).save(self.__path)
            logging.info("Successfully wrote the data to sink.")

        except Exception as e:

            raise RecipesWriterException(self.__absolute_file_path(), e)
