import logging

from common.constants import Constants
from common.recipe_exception import RecipesWriterException
from common.utils import Utils


class DataFrameWriter:

    def __init__(self, data, path, file_format, mode):

        self.__data = data
        self.__path = path
        self.__file_format = file_format
        self.__mode = mode

        logging.debug(
            f"Data will be loaded to '{self.__path}' in '{self.__file_format}' format using '{self.__mode}' mode."
        )

    def __absolute_file_path(self):

        destination_path = self.__path
        if not self.__path.startswith(Constants.S3):
            destination_path = Utils.get_absolute_path(destination_path)

        return destination_path

    def write(self):

        try:

            self.__data\
                .write\
                .option("header", "true")\
                .format(self.__file_format)\
                .mode(self.__mode)\
                .save(self.__path)

        except Exception as e:

            raise RecipesWriterException(self.__absolute_file_path(), e)
