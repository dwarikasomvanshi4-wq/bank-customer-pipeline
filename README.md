# Bank Customer Pipeline

This project implements a Bank Customer Data Pipeline using Databricks Delta Live Tables (DLT).

## Technologies Used
- Databricks
- PySpark
- Delta Live Tables (DLT)

## Pipeline Architecture
- Bronze Layer: Reads raw customer data.
- Silver Layer: Cleans data, removes duplicates, and creates age groups.
- Gold Layer: Produces the final transformed dataset for analytics.
