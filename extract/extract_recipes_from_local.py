import os
from typing import Iterator

from pyspark.sql import SparkSession

from common.recipe_exception import PathNotFoundException, SourceFileNotFoundException
from common.utils import Utils
from extract.extract_recipes import ExtractRecipes


class ExtractRecipesFromLocal(ExtractRecipes):
    """
    This extractor will be responsible for extracting data from Local.
    """

    def __init__(self, spark_session: SparkSession, schema_path: str):
        super().__init__(spark_session, schema_path)

    def get_files(self) -> Iterator[str]:
        """
        Overwriting the parents' method to extract list of files that'll be used for data extraction process.

        :return: List of files from which data needs to be extracted.

        :raise:  PathNotFoundException in case of invalid path.
                 SourceFileNotFoundException in case no source file found in the specified path.
        """

        source_path = Utils.get_absolute_path(self._source_path)

        if os.path.exists(source_path):

            # In-case of directory it's going to scan it and based on configuration filter files having specific
            # extension.
            if os.path.isdir(source_path):

                filenames = filter(lambda x: x.endswith(self._source_file_extension),  os.listdir(source_path))
                files = list(map(lambda x: os.path.join(source_path, x), filenames))

            # In-case of single file it's going to check the extension of that file only
            # extension.
            elif source_path.endswith(self._source_file_extension):

                files = [source_path]

        else:

            raise PathNotFoundException(source_path)

        # In case no source file found in the specified path with desired extension it'll throw the exception.
        if not files:
            raise SourceFileNotFoundException(source_path, self._source_file_extension)

        return files
