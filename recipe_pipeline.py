import logging
import logging.config

from common.constants import Constants
from common.spark_session_builder import SparkSessionBuilder
from extract.data_extractor import DataExtractor
from load.dataframe_writer import DataFrameWriter
from validation.recipe_data_validation import RecipeDataValidation


class RecipePipeline:

    def __init__(self):
        self._app_conf_path = "config/application_conf.ini"
        self._log_conf_path = "config/logging.config"
        self._recipe_schema = "config/schema.json"
        self.__spark_session = SparkSessionBuilder(self._app_conf_path).build()

        logging.config.fileConfig(fname=self._log_conf_path, disable_existing_loggers=True)

    def __get_failure_sink_configuration(self):
        return {
            "path": self.__spark_session.sparkContext.getConf().get(Constants.FAILURE_SINK_PATH),
            "file_format": self.__spark_session.sparkContext.getConf().get(Constants.FAILURE_SINK_FILE_FORMAT),
            "mode": self.__spark_session.sparkContext.getConf().get(Constants.FAILURE_SINK_WRITE_MODE)
        }

    def __get_success_sink_configuration(self):
        return {
            "path": self.__spark_session.sparkContext.getConf().get(Constants.SUCCESS_SINK_PATH),
            "file_format": self.__spark_session.sparkContext.getConf().get(Constants.SUCCESS_SINK_FILE_FORMAT),
            "mode": self.__spark_session.sparkContext.getConf().get(Constants.SUCCESS_SINK_WRITE_MODE)
        }

    def start(self):

        logging.info("Starting the Recipe Pipeline.")

        recipes = DataExtractor.extract(self.__spark_session, self._recipe_schema)

        valid_recipes, invalid_recipes = RecipeDataValidation.validate(recipes)

        DataFrameWriter(valid_recipes, **(self.__get_success_sink_configuration())).write()
        DataFrameWriter(invalid_recipes, **(self.__get_failure_sink_configuration())).write()


if __name__ == '__main__':
    RecipePipeline().start()
