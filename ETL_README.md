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
  * the given data no null and empty values.#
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

Based on the data analysis following are my assumptions:
1. Records are not required for the analysis where cookTime and prepTime is null or empty.
2. cookTime and prepTime duration is not greater than 24 hour.
3. Considering dishes having leftover beef dishes (e.g. Beef Brisket Leftovers) as there ingredients to be a beef dish.
4. Considering dishes having ingredient made of beef (e.g. Beef Broth, Beef Bouillon Cubes) to be a beef dish.
5. Considering dishes that can be prepared by any type of meat including beef to ba a beef dish.
