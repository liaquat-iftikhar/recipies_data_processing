import logging

from pyspark.sql import DataFrame

from common.recipe_exception import RecipesWriterException
from common.utils import Utils


class DataFrameWriter:
    """
    The class will be responsible for writing dataframe to provided destination.
    """

    def __init__(self, data: DataFrame, path: str, file_format: str, mode: str):

        self.__data = data
        self.__path = path
        self.__file_format = file_format
        self.__mode = mode

        logging.debug(
            f"Data will be loaded to '{self.__path}' in '{self.__file_format}' format using '{self.__mode}' mode."
        )

    def write(self) -> None:
        """
        The function will be responsible for writing data to specified location.

        :raise: RecipesWriterException if anything goes wrong in case of writing data to the destination.
        """

        try:

            self.__data\
                .write\
                .option("header", "true")\
                .format(self.__file_format)\
                .mode(self.__mode)\
                .save(self.__path)

        except Exception as e:

            raise RecipesWriterException(Utils.get_absolute_path(self.__path), e)
