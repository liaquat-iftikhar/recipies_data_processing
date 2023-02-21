class Constants:
    """
    Class will be responsible for literals that are used throughout the code e.g. column names, configuration keys etc.
    """

    SPARK_CONFIG = "spark_config"
    SOURCE_CONFIG = "source_config"
    HADOOP_CONFIG = "hadoop_config"
    SUCCESS_SINK_CONFIG = "success_sink_config"
    FAILURE_SINK_CONFIG = "failure_sink_config"

    REQUIRED_CONFIGS = set([SPARK_CONFIG, SOURCE_CONFIG, SUCCESS_SINK_CONFIG, FAILURE_SINK_CONFIG])

    SOURCE_PATH = "source.path"
    SOURCE_FILE_EXTENSION = "source.file.extension"

    SUCCESS_SINK_PATH = "success.sink.path"
    SUCCESS_SINK_FILE_FORMAT = "success.sink.file.format"
    SUCCESS_SINK_WRITE_MODE = "success.sink.write.mode"

    FAILURE_SINK_PATH = "failure.sink.path"
    FAILURE_SINK_FILE_FORMAT = "failure.sink.file.format"
    FAILURE_SINK_WRITE_MODE = "failure.sink.write.mode"

    COLUM_COOK_TIME = "cookTime"
    COLUM_PREP_TIME = "prepTime"
    COLUM_INGREDIENTS = "ingredients"
    COLUM_DIFFICULTY = "difficulty"
    COLUM_AVG_TOTAL_COOKING_TIME = "avg_total_cooking_time"
    COLUM_TOTAL_COOKING_TIME = "total_cooking_time"
    COLUM_RECORD_INVALIDATION_REASON = "recordInvalidationReason"

    MONTHS_IN_YEAR = 12
    DAYS_IN_YEAR = 365
    DAYS_IN_WEEK = 7
    HOURS_IN_DAY = 24
    MINUTES_IN_HOUR = 60
    SECONDS_IN_MINUTES = 60

    S3 = "s3"
    S3_CONTENTS = "Contents"
    S3_KEY = "Key"

    BEEF = "beef"

    LEVEL_EASY = "easy"
    LEVEL_MEDIUM = "medium"
    LEVEL_HARD = "hard"

    ARGUMENTS_PROG = "prog"
    ARGUMENTS_DESCRIPTION = "Process Recipes data."
    ARGUMENTS_APPLICATION_CONFIG = "--application-config"
    ARGUMENTS_APPLICATION_CONFIG_HELP = "Application configuration for the job"
    ARGUMENTS_APPLICATION_CONFIG_REQUIRED = False
    ARGUMENTS_LOGGING_CONFIG = "--logging-config"
    ARGUMENTS_LOGGING_CONFIG_HELP = "Applications' log configuration for the job"
    ARGUMENTS_LOGGING_CONFIG_REQUIRED = False
    ARGUMENTS_SCHEMA_CONFIG = "--schema-config"
    ARGUMENTS_SCHEMA_CONFIG_HELP = "Schema of the data residing in the source."
    ARGUMENTS_SCHEMA_CONFIG_REQUIRED = False

    APP_CONF_PATH = "app_conf_path"
    LOG_CONF_PATH = "log_conf_path"
    SCHEMA_PATH = "schema_path"

    CONFIG = "config"
    APPLICATION_CONF_INI = "application_conf.ini"
    LOGGING_CONFIG = "logging.config"
    SCHEMA_JSON = "schema.json"
