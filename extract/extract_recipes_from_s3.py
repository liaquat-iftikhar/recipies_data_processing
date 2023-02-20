from common.utils import Utils
from extract.extract_recipes import ExtractRecipes


class ExtractRecipesFromS3(ExtractRecipes):

    def __init__(self, spark_session, schema_path):
        super().__init__(spark_session, schema_path)

    def get_files(self):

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

        return files
