import logging
import logging.config

from common.spark_session_builder import SparkSessionBuilder
from extract.data_extractor import DataExtractor
from load.recipes_writer import RecipesWriter


class RecipePipeline:

    def __init__(self):
        self._app_conf_path = "config/application_conf.ini"
        self._log_conf_path = "config/logging.config"
        self._recipe_schema = "config/schema.json"

        logging.config.fileConfig(fname=self._log_conf_path, disable_existing_loggers=True)

        self._logger = logging.getLogger(__name__)

    def start(self):

        logging.info("Starting the Recipe Pipeline.")

        spark_session = SparkSessionBuilder(self._app_conf_path).build()

        recipes = DataExtractor.extract(spark_session, self._recipe_schema)

        RecipesWriter(spark_session, recipes).load()


if __name__ == '__main__':
    RecipePipeline().start()
