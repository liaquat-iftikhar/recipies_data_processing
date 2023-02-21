from pyspark.sql import SparkSession

from common.recipe_exception import SourceFileNotFoundException
from common.utils import Utils
from extract.extract_recipes import ExtractRecipes


class ExtractRecipesFromS3(ExtractRecipes):
    """
    The class is responsible for extracting the data from S3.
    """

    def __init__(self, spark_session: SparkSession, schema_path: str):
        super().__init__(spark_session, schema_path)

    def get_files(self):
        """
        Overwriting the parents' method to extract list of files that'll be used for data extraction process.

        :return: List of files from which data needs to be extracted.

        :raise: SourceFileNotFoundException in case no source file found in the specified path.
        """

        # In-case prefix is provided it's going to scan that prefix and get the list of desired files
        if not self._source_path.endsWith(self._source_file_extension):

            split_path = self._source_path.split("/", 3)
            bucket_name = split_path[2]
            prefix = split_path[3]
            files = list(
                filter(
                    lambda x: x.endsWith(self._source_file_extension),
                    Utils.list_s3_file(bucket_name, prefix)
                )
            )

        else:

            files = [self._source_path]

        # In case no source file found in the specified path with desired extension it'll throw the exception.
        if not files:
            raise SourceFileNotFoundException(self._source_path, self._source_file_extension)

        return files
