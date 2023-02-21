from pyspark.sql.functions import udf
from pyspark.sql.types import BooleanType

from common.recipe_exception import ISODurationParserException
from common.utils import Utils


class RecipesUDF:
    """
    The class will be responsible for holding spark UDFs.
    """

    @staticmethod
    @udf(returnType=BooleanType())
    def is_valid_iso_duration(duration: str) -> bool:
        """
        A UDF to determine whether the provided duration is a valid ISO duration or not.

        :param duration: Any arbitrary string.

        :return: whether the specified duration is ISO or not.
        """

        try:
            # Parsing the specified duration. If parsed successfully then it means it's a valid ISO duration so will
            # return True in this case.
            Utils.iso_duration_to_minutes(duration)
            return True

        except ISODurationParserException as _:
            # In case of ISODurationParserException exception it means the specified duration was not an ISO so
            # returning False
            return False

    """
    This UDF is responsible for converting ISO duration to minutes. 
    
    NOTE: This function expects only valid values of ISO duration. So please filter out the data having invalid ISO 
          duration first to avoid any errors.
    """
    iso_duration_to_minutes_udf = udf(lambda duration: Utils.iso_duration_to_minutes(duration))
