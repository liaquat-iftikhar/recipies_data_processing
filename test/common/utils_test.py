import os
import unittest
from unittest.mock import MagicMock

from common.constants import Constants
from common.recipe_exception import ISODurationParserException
from common.utils import Utils


class UtilsTest(unittest.TestCase):
    """
    Class is responsible for testing Utils.
    """

    def test_iso_duration_to_minutes(self):
        """
        This function will test the iso_duration_to_minutes function. It'll try to pass valid and invalid ISO durations
        to the function if it behaves expectedly then the test will pass otherwise it'll fail.
        """

        self.assertRaises(ISODurationParserException, Utils.iso_duration_to_minutes, None)
        self.assertRaises(ISODurationParserException, Utils.iso_duration_to_minutes, "PT")
        self.assertRaises(ISODurationParserException, Utils.iso_duration_to_minutes, "")
        self.assertRaises(ISODurationParserException, Utils.iso_duration_to_minutes, "HelloFresh")

        self.assertEqual(Utils.iso_duration_to_minutes("PT0M"), 0)
        self.assertEqual(Utils.iso_duration_to_minutes("PT120M"), 120)
        self.assertEqual(Utils.iso_duration_to_minutes("PT1H120M"), 180)
        self.assertEqual(Utils.iso_duration_to_minutes("PT01H120M"), 180)

    def test_get_absolute_path(self):
        """
        The test will pass if the absolute path is returned is same in case of relative and absolute path otherwise
        it'll fail.
        """

        current_file_relative_path = os.path.basename(__file__)
        current_file_absolute_path = os.path.abspath(current_file_relative_path)

        self.assertEqual(Utils.get_absolute_path(current_file_relative_path), current_file_absolute_path)
        self.assertEqual(Utils.get_absolute_path(current_file_absolute_path), current_file_absolute_path)

    def test_list_s3_file(self):
        """
        The function will check that the listing of S3 file behaves expectedly.
        :return:
        """

        s3_api_response = {
            Constants.S3_CONTENTS: [
                {
                    Constants.S3_KEY: "key_1"
                },
                {
                    Constants.S3_KEY: "key_2"
                },
                {
                    Constants.S3_KEY: "key_3"
                }
            ]
        }

        Utils.s3_client.list_objects = MagicMock(return_value=s3_api_response)

        files = list(Utils.list_s3_file("", ""))

        self.assertEqual(len(files), 3)
        self.assertEqual(files, ["key_1", "key_2", "key_3"])


if __name__ == '__main__':
    unittest.main()
