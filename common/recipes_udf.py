from pyspark.sql.functions import udf
from pyspark.sql.types import BooleanType

from common.recipe_exception import ISODurationParserException
from common.utils import Utils


class RecipesUDF:

    @staticmethod
    @udf(returnType=BooleanType())
    def is_valid_iso_duration(duration):

        try:

            Utils.iso_duration_to_minutes(duration)
            return True

        except ISODurationParserException as _:

            return False

    iso_duration_to_minutes_udf = udf(lambda duration: Utils.iso_duration_to_minutes(duration))


