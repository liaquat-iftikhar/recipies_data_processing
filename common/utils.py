import os
import argparse
from typing import Iterator

import boto3
from isoduration import parse_duration
from isoduration.parser.exceptions import NoTime, DurationParsingException, EmptyDuration, IncorrectDesignator, \
    OutOfDesignators, UnknownToken, UnparseableValue

from common.constants import Constants
from common.recipe_exception import ISODurationParserException, ArgumentParserException


class Utils:
    """
    A class that will be exposing generic functionalities to other classes.
    """

    # Entry point to S3 functionalities.
    s3_client = boto3.client('s3')

    @staticmethod
    def iso_duration_to_minutes(duration: str) -> int:
        """
        The utility function for converting iso duration to minutes.

        :param duration: A string representing iso duration.

        :return: Total number of minutes in the specified ISO duration.

        :raise:  ISODurationParserException if it fails to parse the given input.
        """

        try:

            duration = parse_duration(duration)

            # Converting years to their respective minutes
            total_minutes = (float(duration.date.years)
                             * Constants.DAYS_IN_YEAR
                             * Constants.HOURS_IN_DAY
                             * Constants.MINUTES_IN_HOUR)

            # Converting months to their respective minutes and add it to the previous calculation.
            total_minutes += (float(duration.date.months)
                              * (Constants.DAYS_IN_YEAR / Constants.MONTHS_IN_YEAR)
                              * Constants.HOURS_IN_DAY
                              * Constants.MINUTES_IN_HOUR)

            # Converting weeks to their respective minutes and add it to the previous calculation.
            total_minutes += (float(duration.date.weeks)
                              * Constants.DAYS_IN_WEEK
                              * Constants.HOURS_IN_DAY
                              * Constants.MINUTES_IN_HOUR)

            # Converting days to their respective minutes and add it to the previous calculation.
            total_minutes += (float(duration.date.days)
                              * Constants.HOURS_IN_DAY
                              * Constants.MINUTES_IN_HOUR)

            # Converting hours to their respective minutes and add it to the previous calculation.
            total_minutes += float(duration.time.hours) * Constants.MINUTES_IN_HOUR

            # Adding minutes to the previous calculation.
            total_minutes += float(duration.time.minutes)

            # Converting seconds to their respective minutes and add it to the previous calculation.
            total_minutes += (float(duration.time.seconds) / Constants.SECONDS_IN_MINUTES)

            return round(total_minutes)

        except (NoTime,
                DurationParsingException,
                EmptyDuration,
                IncorrectDesignator,
                OutOfDesignators,
                UnknownToken,
                UnparseableValue,
                TypeError) as error:

            raise ISODurationParserException(duration, error)

    @staticmethod
    def get_absolute_path(path: str) -> str:
        """
        A utility function to determine the absolute path of given path.
        NOTE: The function expects only valid paths. The invalid checks needs to handled beforehand.

        :param path: The path whose absolute path is required.

        :return: Absolute path of given input.
        """
        if not path.startswith(Constants.S3):
            # In case of non-S3 path, If the path is relative then convert it to absolute path otherwise just returns
            # the path provided in the input.
            return os.path.abspath(path) if not os.path.isabs(path) else path
        else:
            path

    @staticmethod
    def list_s3_file(bucket_name: str, prefix: str) -> Iterator[str]:
        """
        A utility function to list S3 files in specified bucket.

        :param bucket_name: The name of the bucket to check.
        :param prefix: The prefix after which the files need to be checked.

        :return: An iterator of s3 files path.
        """

        response = Utils.s3_client.list_objects(Bucket=bucket_name, Prefix=prefix)
        for content in response.get(Constants.S3_CONTENTS, []):
            yield content.get(Constants.S3_KEY)

    @staticmethod
    def get_command_line_arguments() -> dict():
        """
        Get the command line arguments and parse it.

        :return: The dict containing command line arguments.
        """

        try:

            _parse = argparse.ArgumentParser(
                prog=Constants.ARGUMENTS_PROG, description=Constants.ARGUMENTS_DESCRIPTION)

            _parse.add_argument(
                Constants.ARGUMENTS_APPLICATION_CONFIG,
                help=Constants.ARGUMENTS_APPLICATION_CONFIG_HELP,
                required=Constants.ARGUMENTS_APPLICATION_CONFIG_REQUIRED
            )

            _parse.add_argument(
                Constants.ARGUMENTS_LOGGING_CONFIG,
                help=Constants.ARGUMENTS_LOGGING_CONFIG_HELP,
                required=Constants.ARGUMENTS_LOGGING_CONFIG_REQUIRED
            )

            _parse.add_argument(
                Constants.ARGUMENTS_SCHEMA_CONFIG,
                help=Constants.ARGUMENTS_SCHEMA_CONFIG_HELP,
                required=Constants.ARGUMENTS_SCHEMA_CONFIG_REQUIRED
            )

            return _parse.parse_args()

        except Exception as error:

            raise ArgumentParserException(error)

    @staticmethod
    def get_default_configuration_paths() -> dict():
        """
        Extract the default configuration path.

        :return: the dict from the default configuration path.
        """
        config_folder_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), Constants.CONFIG)
        app_conf_path = os.path.join(config_folder_path, Constants.APPLICATION_CONF_INI)
        log_conf_path = os.path.join(config_folder_path, Constants.LOGGING_CONFIG)
        schema_path = os.path.join(config_folder_path, Constants.SCHEMA_JSON)

        return {
            Constants.APP_CONF_PATH: app_conf_path,
            Constants.LOG_CONF_PATH: log_conf_path,
            Constants.SCHEMA_PATH: schema_path
        }

    @staticmethod
    def get_configuration_paths(arguments: dict) -> dict():
        """
        Get the application configuration path.

        :param arguments: The dict of command line arguments.

        :return: The dict of final configurations.
        """

        configuration_paths = Utils.get_default_configuration_paths()

        if arguments.application_config:
            configuration_paths[Constants.APP_CONF_PATH] = arguments.application_config

        if arguments.logging_config:
            configuration_paths[Constants.LOG_CONF_PATH] = arguments.logging_config

        if arguments.schema_config:
            configuration_paths.update[Constants.SCHEMA_PATH] = arguments.schema_config

        return configuration_paths



