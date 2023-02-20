import configparser
import logging

from pyspark import SparkConf
from pyspark.sql import SparkSession

from common.constants import Constants
from common.recipe_exception import MissingConfigurations, SparkSessionBuilderException


class SparkSessionBuilder:

    def __init__(self, app_config_path):
        self.__spark_session = None
        self.__app_config_path = app_config_path
        self.__config = configparser.ConfigParser()
        self.__config.read(self.__app_config_path)

    def __get_configs(self):

        validation_result = Constants.REQUIRED_CONFIGS - set(self.__config.sections())
        if validation_result:
            raise MissingConfigurations(validation_result)

        conf = SparkConf()

        [conf.setAll(self.__config.items(c)) for c in Constants.REQUIRED_CONFIGS]

        return conf

    def __set_hadoop_config(self):

        if Constants.HADOOP_CONFIG in self.__config.sections():

            configs = self.__config.items(Constants.HADOOP_CONFIG)
            hadoop_config = self.__spark_session.sparkContext._jsc.hadoopConfiguration()

            for key, value in configs:
                hadoop_config.set(key, value)

    def build(self):

        logging.debug("Building spark session")

        conf = self.__get_configs()

        try:

            self.__spark_session = SparkSession.builder.config(conf=conf).getOrCreate()
            self.__set_hadoop_config()

            self.__spark_session.sparkContext.setLogLevel("ERROR")

            return self.__spark_session

        except Exception as e:
            raise SparkSessionBuilderException(e)
