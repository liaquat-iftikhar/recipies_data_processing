import os

from common.recipe_exception import PathNotFoundException, SourceFileNotFoundException
from common.utils import Utils
from extract.extract_recipes import ExtractRecipes


class ExtractRecipesFromLocal(ExtractRecipes):

    def __init__(self, spark_session, schema_path):
        super().__init__(spark_session, schema_path)

    def get_files(self):

        source_path = Utils.get_absolute_path(self._source_path)

        if os.path.exists(source_path):

            if os.path.isdir(source_path):

                filenames = filter(lambda x: x.endswith(self._source_file_extension),  os.listdir(source_path))
                files = list(map(lambda x: os.path.join(source_path, x), filenames))

            elif source_path.endswith(self._source_file_extension):

                files = [source_path]

            else:

                raise SourceFileNotFoundException(source_path, self._source_file_extension)

        else:

            raise PathNotFoundException(source_path)

        return files
