import os
import unittest

from common.spark_session_builder import SparkSessionBuilder
from extract.extract_recipes_from_local import ExtractRecipesFromLocal


class ExtractRecipesTest(unittest.TestCase):
    """
    The class will be responsible for testing ExtractRecipes script.
    """

    @classmethod
    def setUpClass(cls):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        test_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
        cls.app_config_path = os.path.join(test_dir, "config\\application_conf.ini")
        cls.schema_file_path = os.path.join(test_dir, "config\\schema.json")
        cls.input_file_path = os.path.join(test_dir, "input\\recipes-000.json")
        cls.spark = SparkSessionBuilder(cls.app_config_path).build()

    def test_local_extractor_valid_path(self):
        """
        The test will check if the local_extractor_valid_path is able to get the file path. If not then test will fail
        otherwise it'll pass.
        """

        local_extractor = ExtractRecipesFromLocal(self.spark, self.schema_file_path)
        files = local_extractor.get_files()

        self.assertEqual(len(files), 1)
        self.assertEqual(files[0], os.path.abspath(self.input_file_path))

    @classmethod
    def tearDownClass(cls):
        cls.spark.stop()


if __name__ == '__main__':
    unittest.main()
