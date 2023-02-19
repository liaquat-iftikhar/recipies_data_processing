class RecipeException(Exception):

    def __init__(self, message, error):
        super().__init__(message)
        self.error = error


class SparkSessionBuilderException(RecipeException):

    def __init__(self, exception: Exception):
        message = f"Unable to build spark session."
        super().__init__(message, exception)


class PathNotFoundException(RecipeException):

    def __init__(self, path):
        message = f"Unable to find path {path}"
        super().__init__(message, None)


class MissingConfigurations(RecipeException):

    def __init__(self, missing_configs):
        message = f" {','.join(missing_configs)} section(s) is/are required in the config."
        super().__init__(message, None)


class RecipesExtractionException(RecipeException):

    def __init__(self, exception):
        message = "Error occurred while extracting the recipes."
        super().__init__(message, exception)


class RecipesWriterException(RecipeException):

    def __init__(self, path, exception):
        message = f"Error occurred while writing the data to '{path}'."
        super().__init__(message, exception)
