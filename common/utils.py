import os

import boto3
from isoduration import parse_duration
from isoduration.parser.exceptions import NoTime, DurationParsingException, EmptyDuration, IncorrectDesignator, \
    OutOfDesignators, UnknownToken, UnparseableValue

from common.constants import Constants
from common.recipe_exception import ISODurationParserException


class Utils:

    s3_client = boto3.client('s3')

    @staticmethod
    def iso_duration_to_minutes(duration):

        try:

            duration = parse_duration(duration)

            total_minutes = (float(duration.date.years)
                             * Constants.DAYS_IN_YEAR
                             * Constants.HOURS_IN_DAY
                             * Constants.MINUTES_IN_HOUR)

            total_minutes += (float(duration.date.months)
                              * (Constants.DAYS_IN_YEAR / Constants.MONTHS_IN_YEAR)
                              * Constants.HOURS_IN_DAY
                              * Constants.MINUTES_IN_HOUR)

            total_minutes += (float(duration.date.weeks)
                              * Constants.DAYS_IN_WEEK
                              * Constants.HOURS_IN_DAY
                              * Constants.MINUTES_IN_HOUR)

            total_minutes += (float(duration.date.days)
                              * Constants.HOURS_IN_DAY
                              * Constants.MINUTES_IN_HOUR)

            total_minutes += float(duration.time.hours) * Constants.MINUTES_IN_HOUR

            total_minutes += float(duration.time.minutes)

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
    def get_absolute_path(path):

        return os.path.abspath(path) if not os.path.isabs(path) else path

    @staticmethod
    def list_s3_file(bucket_name, prefix):

        response = Utils.s3_client.list_objects(Bucket=bucket_name, Prefix=prefix)
        for content in response.get(Constants.S3_CONTENTS, []):
            yield content.get(Constants.S3_KEY)
