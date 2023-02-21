import logging

from common.utils import Utils
from recipe_pipeline import RecipePipeline


class Main:

    @staticmethod
    def main():

        logging.debug("Parsing the command line arguments.")
        arguments = Utils.get_command_line_arguments()
        logging.debug(f"Command line arguments are {arguments}")

        logging.debug("Getting the process configurations path.")
        configuration_paths = Utils.get_configuration_paths(arguments)
        logging.debug(f"Configuration paths are {configuration_paths}.")

        RecipePipeline(**configuration_paths).start()


if __name__ == '__main__':
    Main.main()
