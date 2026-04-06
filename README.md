````

**NOTE:** Was not able to use S3 as a data source and/or data destination due to non availablity of AWS account.

````

# Recipes Data Processing

In this project we are going to transform the recipes data and extract the desired insight from the data. Once data is 
ready will then dump to the sink/destination defined in the project's configurations. 

# Data Analysis

I did the analysis of the provided chunk of data and following are my findings for each column.

* cookTime
  * There are 58 records where cookTime is invalid (only PT is specified).
  * There are 326 record where cookTime is not specified (field is empty).
  * There is no null values.
* datePublished
  * For the given data no null and empty values.
* description
  * the given data no null and empty values.
* image
  * For the given data no null and empty values.
* ingredients
  * For the given data no null and empty values.
  * In the given data found 47 occurrences where ingredients contains beef(The search was case-insensitive).
* name
  * There are 3 occurrences where name is not specified (field is empty).
  * For the given data no null values.
* prepTime
  * There are 3 records whose prepTime is not given(only PT is specified).
  * There are 303 record where cookTime is not specified (field is empty).
  * There is no null values.
* recipeYield
  * It's null for all the records.
* url
  * For the given data no null and empty values.

## Outcome
Based on the description of task found 47 valid records which will get processed by the pipeline. A valid record is 
defined as the record having valid value of cookTime and prepTime. Also, the ingredients of the recipe contains beef.

# Assumptions
## In Application Design

Based on the data analysis following are my assumptions:
1. Records are not required for the analysis where cookTime and prepTime is null or empty.
2. Considering dishes having leftover beef dishes (e.g. Beef Brisket Leftovers) as there ingredients to be a beef dish.
3. Considering dishes having ingredient made of beef (e.g. Beef Broth, Beef Bouillon Cubes) to be a beef dish.
4. Considering dishes that can be prepared by any type of meat including beef to ba a beef dish.

# Algorithm

1. [Extract](
https://github.com/hellofreshdevtests/iftikhar1995-data-engineering-test/blob/master/recipe_pipeline.py#L40-L42)
recipes data from the data source ( specified in the [application_conf.ini](
https://github.com/hellofreshdevtests/iftikhar1995-data-engineering-test/blob/master/config/application_conf.ini#L10-L12)
).
2. [Validate](
https://github.com/hellofreshdevtests/iftikhar1995-data-engineering-test/blob/master/recipe_pipeline.py#L44-L46
) the extracted data.
3. [Calculate](
https://github.com/hellofreshdevtests/iftikhar1995-data-engineering-test/blob/master/recipe_pipeline.py#L48-L50
) the average cooking time, and difficulty of valid recipes.
4. [Write](
https://github.com/hellofreshdevtests/iftikhar1995-data-engineering-test/blob/master/recipe_pipeline.py#L52-L54
) the calculation to the destination( specified in the [application_conf.ini](
https://github.com/hellofreshdevtests/iftikhar1995-data-engineering-test/blob/master/config/application_conf.ini#L13-L16
))
5. [Write](
https://github.com/hellofreshdevtests/iftikhar1995-data-engineering-test/blob/master/recipe_pipeline.py#L52-L54
) the validation failed recipes to failure sink( specified in the [application_conf.ini](
https://github.com/hellofreshdevtests/iftikhar1995-data-engineering-test/blob/master/config/application_conf.ini#L18-L21
)) 

# Projects Setup

## Local Mode

### Pre-requisites

- [Conda 23.1.0](https://docs.conda.io/en/latest/miniconda.html) should be installed and configured on your machine.
- [Spark 3.3.2](https://spark.apache.org/downloads.html) should be configured on your machine including necessary 
environment variables.
- The project should be downloaded on your machine.
- In case the datasource or/and destination is S3, your machine should have access to read or/and write permission 
configured. Also, in case of S3 datasource hadoop configurations needs to be added in  [application_conf.ini](
https://github.com/hellofreshdevtests/iftikhar1995-data-engineering-test/blob/master/config/application_conf.ini
). For example: 
````

[hadoop_config]
fs.s3n.impl = org.apache.hadoop.fs.s3native.NativeS3FileSystem
fs.s3n.endpoint = s3-us-east-2.amazonaws.com

````

**NOTE:** For windows %SPARK_HOME%/hadoop/bin should contain [hadoop.dll](
https://github.com/steveloughran/winutils/blob/master/hadoop-3.0.0/bin/hadoop.dll
) and [winutils](https://github.com/steveloughran/winutils/blob/master/hadoop-3.0.0/bin/winutils.exe).

### Setup
1. Open terminal and navigate to your projects' directory.
2. Update conda using `` conda update --name base conda --yes `` command.
3. Select the command line utility to be used with conda. Let's say for windows I'm going to choose powershell by using
`` conda init powershell `` command.
4. Create the conda environment using `` conda env create --file environment.yml `` command.
5. Once created please add ``PYSPARK_PYTHON`` environment variable having path to python belonging to your conda 
environment like `` %HOME%/miniconda3/envs/<CONDA_ENVIORNMENT_NAME>/python ``.
6. Execute the pipeline by running `` python main.py `` command.

## Cluster Mode
### Pre-requisites
1. Cluster should be up and running.
2. Cluster should have access to data source and data destinations.
3. The dependencies of the code should be available in compressed format. In order to do so please execute 
`` conda pack -f -o recipes_pipeline_env.tar.gz `` command.
4. Hadoop's configurations needs to be added in  [application_conf.ini](
https://github.com/hellofreshdevtests/iftikhar1995-data-engineering-test/blob/master/config/application_conf.ini
). For example: 
````

[hadoop_config]
fs.s3n.impl = org.apache.hadoop.fs.s3native.NativeS3FileSystem
fs.s3n.endpoint = s3-us-east-2.amazonaws.com

````

### Setup
1. Set `` PYSPARK_PYTHON=.environment/bin/python3 `` as environment variable.
2. Run following command to deploy application on the cluster:
````

spark-submit --master yarn --deploy-mode cluster --conf "spark.yarn.maxAppAttempts=1" --archives 
/location/of/recipes_pipeline_env.tar.gz /location/of/main.py

````

# Task Associated with Bonus Points
## Config management
The project has the following configuration files:
1. [application_conf.ini](
https://github.com/hellofreshdevtests/iftikhar1995-data-engineering-test/blob/master/config/application_conf.ini)
2. [logging.config](
https://github.com/hellofreshdevtests/iftikhar1995-data-engineering-test/blob/master/config/logging.config
)
3. [schema.json](
https://github.com/hellofreshdevtests/iftikhar1995-data-engineering-test/blob/master/config/schema.json
)

### APPLICATION_CONF.INI
This file contains the configuration related to application which includes spark configurations, hadoop configurations,
data source configuration, data sink configuration (both success and failure). You can update the default file, or you 
can pass a new one while running the ``main.py`` script using command line arguments e.g. 
`` python main.py --application-config <Path to new file>``

### LOGGING.CONFIG
This file contains the configuration regarding the logs of the application. Weather you want to change the log level or
add a new handler you can do it in the configuration file. You can update the default file, or you 
can pass a new one while running the ``main.py`` script using command line arguments e.g. 
`` python main.py --logging-config <Path to new file>``

### SCHEMA.JSON
This file contains the schema of the data source. With this you can easily add a new column, change type, 
apply constraints on the data or remove an existing column. Note that you can easily remove column which is not 
being referred by the code otherwise you might need to refactor the code. You can update the default file, or you 
can pass a new one while running the ``main.py`` script using command line arguments e.g. 
`` python main.py ---schema-config <Path to new file>``

#### NOTE
You can pass all three argument to ``main.py`` but if you don't specify them while running the code, it will pick the 
default configurations.

## Data Quality Checks
The data quality checks has been added in the code. Please see [recipe_data_validation.py](
https://github.com/hellofreshdevtests/iftikhar1995-data-engineering-test/blob/master/validation/recipe_data_validation.py
) script.

## CI/CD Implement
I`ll be using jenkins for building CI/CD pipeline and the process would look like as follows:

1. Once the PR is approved and the feature branch is merged into the master, the pipeline will first execute the 
unit-tests. If failed the pipeline will send notification via email and/or slack otherwise the deployment of QA 
environment will get triggered. 
2. Deployment on QA environment includes:
   1. Creation of container having conda installed and configured.
   2. Fetch the code from the repo.
   3. Create conda environment from projects' ``environment.yml`` file.
   4. Pack the dependencies of the project using ``conda pack`` command.
   5. Push the code and packed dependencies to S3.(User will use this for spark-submit command...)
3. Once testing is complete and the code is ready to ship to the production the user will manually trigger the 
deployment job of PROD which have similar steps involved.

## Application Diagnose
### Code Issues

- For better visibility you can set the log level to more granularity.
- We can debug the application locally by using a chunk of prod data as this data is not sensitive.

### Performance Issues

- First I'll check the spark UI to track the step or steps that are taking longer time.
- Once identified, I'll try to find out the cause of it and try to eliminate it. Following can be some potential issues
  and the way to resolve them.
  - If there is a lot of network traffic activity then it might be possible that a lot of shuffling is happening in 
    the job. If that's the case then it can be removed by sorting the data at firsthand. Also,
  - we can change the shuffle compression algorithm if the application is consuming a lot of memory while shuffling. 
  - We can also change the shuffle partition size if needed. By default, its value is 200. But, 200 partitions does not 
    make any sense if we have files of few GB(s). Also, it might be a case that 200 partitions are not enough due to the
    size of data. So, we should change them according to the amount of data we need to process via Spark SQL.
  - If a small dataset is present then it'll be a good idea to broadcast it.
- There might be a possibility that the cluster's resources are not enough to handle the size of data. In this case we 
  need to enhance the cluster as decided by the team.

## Pipeline Scheduling
Will be using the airflow for scheduling this solution at an agreed upon interval. The airflow pipeline will have 
the following task:

1. Prepare configuration files for the process. 
2. Create a cluster.
3. Submit the spark job to the cluster with the created configurations.
4. Delete the cluster.
5. Notify the job state via email or/and slack.
