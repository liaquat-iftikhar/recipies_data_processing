class RecipeException(Exception):

    def __init__(self, message: str, error: Exception):
        super().__init__(message)
        self.error = error


class SparkSessionBuilderException(RecipeException):

    def __init__(self, exception: Exception):
        message = f"Unable to build spark session."
        super().__init__(message, exception)


class PathNotFoundException(RecipeException):

    def __init__(self, path: str):
        message = f"Unable to find path {path}"
        super().__init__(message, None)


class SourceFileNotFoundException(RecipeException):

    def __init__(self, file_path: str, file_extension: str):
        message = f"Unable to find the source file at '{file_path}' with extension '{file_extension}'"
        super().__init__(message, None)


class MissingConfigurationsException(RecipeException):

    def __init__(self, missing_configs: list):
        message = f" {','.join(missing_configs)} section(s) is/are required in the config."
        super().__init__(message, None)


class RecipesExtractionException(RecipeException):

    def __init__(self, exception: Exception):
        message = "Error occurred while extracting the recipes."
        super().__init__(message, exception)


class RecipesWriterException(RecipeException):

    def __init__(self, path: str, exception: Exception):
        message = f"Error occurred while writing the data to '{path}'."
        super().__init__(message, exception)


class ISODurationParserException(RecipeException):

    def __init__(self, duration: str, exception: Exception):
        message = f"Error occurred while parsing iso duration '{duration}'."
        super().__init__(message, exception)


class DataValidationException(RecipeException):

    def __init__(self, exception: Exception):
        message = f"Error occurred while validating the data."
        super().__init__(message, exception)


class AverageCookingTimeCalculationException(RecipeException):

    def __init__(self, exception: Exception):
        message = f"Error occurred while calculating the average cooking time and it's difficulty."
        super().__init__(message, exception)


class ArgumentParserException(RecipeException):

    def __init__(self, exception: Exception):
        message = f"Error occurred while parsing command line arguments."
        super().__init__(message, exception)
