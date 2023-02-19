import os

from common.recipe_exception import PathNotFoundException
from extract.extract_recipes import ExtractRecipes


class ExtractRecipesFromLocal(ExtractRecipes):

    def __init__(self, spark_session, schema_path):
        super().__init__(spark_session, schema_path)

    def get_files(self):

        source_path = os.path.abspath(self._source_path) if not os.path.isabs(self._source_path) else self._source_path

        if os.path.exists(source_path):
            if os.path.isdir(source_path):
                filenames = filter(lambda x: x.endswith('json'),  os.listdir(source_path))
                files = list(map(lambda x: os.path.join(source_path, x), filenames))
            else:
                files = [source_path]
        else:
            raise PathNotFoundException(source_path)

        return files
