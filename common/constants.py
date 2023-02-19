class Constants:

    SPARK_CONFIG = "spark_config"
    SOURCE_CONFIG = "source_config"
    HADOOP_CONFIG = "hadoop_config"
    SINK_CONFIG = "sink_config"

    REQUIRED_CONFIGS = set([SPARK_CONFIG, SOURCE_CONFIG, SINK_CONFIG])

    SOURCE_PATH = "source.path"
    SINK_PATH = "sink.path"
    SINK_FILE_FORMAT = "sink.file.format"
    SINK_WRITE_MODE = "sink.write.mode"
