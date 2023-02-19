import boto3

from extract.extract_recipes import ExtractRecipes


class ExtractRecipesFromS3(ExtractRecipes):

    def __init__(self, spark_session, schema_path):
        super().__init__(spark_session, schema_path)
        self._s3_client = boto3.client('s3')

    def __list_files(self, bucket_name, prefix):
        response = self._s3_client.list_objects(Bucket=bucket_name, Prefix=prefix)
        for content in response.get('Contents', []):
            yield content.get('Key')

    def get_files(self):

        if not self._source_path.endsWith(".json"):

            split_path = self._source_path.split("/", 3)
            bucket_name = split_path[2]
            prefix = split_path[3]
            files = list(filter(lambda x: x.endsWith(".json"), self.__list_files(bucket_name, prefix)))

        else:

            files = [self._source_path]

        return files
