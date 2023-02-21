import configparser
import logging

from pyspark import SparkConf
from pyspark.sql import SparkSession

from common.constants import Constants
from common.recipe_exception import MissingConfigurationsException, SparkSessionBuilderException


class SparkSessionBuilder:
    """
    The class will be responsible for creating spark session and add adding user specified configuration to spark
    context.
    """

    def __init__(self, app_config_path: str):
        self.__spark_session = None
        self.__app_config_path = app_config_path
        self.__config = configparser.ConfigParser()
        self.__config.read(self.__app_config_path)

    def __get_configs(self) -> SparkConf:
        """
        A utility function that will validate and create spark conf object with user specified configuration.

        :return: The spark configurations.

        :raise:  MissingConfigurationsException if required section is not specified in the configuration file.
        """

        # Checking if the provided config file has required section
        validation_result = Constants.REQUIRED_CONFIGS - set(self.__config.sections())
        if validation_result:
            # Raising the exception if any one of the required section is missing.
            raise MissingConfigurationsException(validation_result)

        conf = SparkConf()

        # Adding the user specified configuration in spark context
        [conf.setAll(self.__config.items(c)) for c in Constants.REQUIRED_CONFIGS]

        return conf

    def __set_hadoop_config(self) -> None:
        """
        Utility function responsible for setting hadoop configurations, if specified.

        :return: Nothing just modify the class referenced objects' properties.
        """

        if Constants.HADOOP_CONFIG in self.__config.sections():

            configs = self.__config.items(Constants.HADOOP_CONFIG)
            hadoop_config = self.__spark_session.sparkContext._jsc.hadoopConfiguration()

            for key, value in configs:
                hadoop_config.set(key, value)

    def build(self) -> SparkSession:
        """
        A function visible to outside class for building spark session object.

        :return: An entry point to spark functionality.

        :raise: SparkSessionBuilderException if anything went wrong while creating spark session object.
        """

        logging.debug("Building spark session")

        # Preparing spark configurations from user specified configurations.
        conf = self.__get_configs()

        try:

            # Building the spark session
            self.__spark_session = SparkSession.builder.config(conf=conf).getOrCreate()

            # Setting the user specified hadoop configurations in the above created spark session.
            self.__set_hadoop_config()

            # To reduce the noise of logs setting the spark context log level to ERROR.
            self.__spark_session.sparkContext.setLogLevel("ERROR")

            return self.__spark_session

        except Exception as e:

            raise SparkSessionBuilderException(e)
