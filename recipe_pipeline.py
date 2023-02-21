import logging
import logging.config

from common.constants import Constants
from common.spark_session_builder import SparkSessionBuilder
from extract.data_extractor import DataExtractor
from load.dataframe_writer import DataFrameWriter
from transform.average_cooking_time import AverageCookingTime
from validation.recipe_data_validation import RecipeDataValidation


class RecipePipeline:

    def __init__(self, app_conf_path, log_conf_path, schema_path):
        self._app_conf_path = app_conf_path
        self._log_conf_path = log_conf_path
        self._recipe_schema = schema_path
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

        logging.info("Starting the recipe pipeline.")

        logging.info("Extracting the data from source.")
        recipes = DataExtractor.extract(self.__spark_session, self._recipe_schema)
        logging.info("Data extraction completed successfully.")

        logging.info("Validating the extracted data.")
        valid_recipes, invalid_recipes = RecipeDataValidation.validate(recipes)
        logging.info("Data validation completed successfully.")

        logging.info("Calculating the average cooking time and it's respective difficulty.")
        recipes_average_cooking_time = AverageCookingTime(valid_recipes).calculate()
        logging.info("Average cooking time and difficulty calculation completed successfully.")

        logging.info("Writing the average cooking time and it's difficulty to configured location.")
        DataFrameWriter(recipes_average_cooking_time, **(self.__get_success_sink_configuration())).write()
        logging.info("Successfully wrote the average cooking time and it's difficulty to configured location.")

        logging.info("Writing the records which didn't pass the validation checks to configured location.")
        DataFrameWriter(invalid_recipes, **(self.__get_failure_sink_configuration())).write()
        logging.info("Successfully wrote the records which didn't pass the validation checks to configured location.")

        logging.info("Recipe pipeline completed successfully.")


if __name__ == '__main__':
    RecipePipeline().start()
