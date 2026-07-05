from pyspark.sql.functions import when, col
from pyspark import pipelines as dp

@dp.table(name="bronze_customers")
def bronze_customers():
    return (
        spark.read.format("csv")
        .option("header", "true")
        .option("inferSchema", "true")
        .load("/Volumes/workspace/default/bank_customer/Bank Customer Churn Prediction.csv")
    )

@dp.table(name="silver_customers")
def silver_customers():
    df = dp.read("bronze_customers")
    return (
        df.dropDuplicates()
          .withColumn(
              "age_group",
              when(col("age") < 30, "Young")
              .when(col("age") < 50, "Adult")
              .otherwise("Senior")
          )
    )

@dp.table(name="gold_customers")
def gold_customers():
    return dp.read("silver_customers")