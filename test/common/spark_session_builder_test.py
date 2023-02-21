import os
import unittest

from common.spark_session_builder import SparkSessionBuilder


class SparkSessionBuilderTest(unittest.TestCase):
    """
    The class will be responsible for testing SparkSessionBuilder class.
    """

    @classmethod
    def setUpClass(cls):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        test_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
        cls.app_config_path = os.path.join(test_dir, "config\\application_conf.ini")

    def test_spark_session_creation_and_config(self):
        """
        It'll try to create a spark session and apply user specified configuration to spark. In case of failure the test
        will fail and in case of success it'll first stop the session and then mark the test as done.
        :return:
        """

        try:

            spark_session = SparkSessionBuilder(self.app_config_path).build()

            spark_session.stop()

        except Exception as _:

            self.fail("Unable to build spark session.")


if __name__ == '__main__':
    unittest.main()
