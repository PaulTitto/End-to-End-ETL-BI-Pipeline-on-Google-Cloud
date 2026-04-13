# End-to-End ETL Data Pipeline on Google Cloud

This project demonstrates a complete data analytics pipeline built on Google Cloud Platform (GCP). It covers the entire lifecycle of data—from generation and ingestion to transformation, warehousing, and visualization—with a focus on data privacy and automated orchestration.

## Project Overview
The goal of this project is to build a scalable ETL (Extract, Transform, Load) pipeline that handles employee data securely. It features a no-code transformation layer and automated workflows to ensure data is analytics-ready while protecting sensitive information through masking and encoding.

## Architecture
The pipeline follows a modern cloud-native architecture:
1. **Data Generation:** Python script simulating raw employee data.
2. **Ingestion:** Landing raw files in **Google Cloud Storage (GCS)**.
3. **Transformation:** Using **Cloud Data Fusion** for data cleaning and PII masking.
4. **Data Warehousing:** Loading processed data into **BigQuery**.
5. **Business Intelligence:** Visualizing insights via **Looker Studio**.
6. **Orchestration:** Automating tasks with **Cloud Composer (Apache Airflow)**.



## Tech Stack
* **Cloud Provider:** Google Cloud Platform (GCP)
* **Languages:** Python (Faker, Pandas)
* **Storage:** Cloud Storage, BigQuery
* **ETL Tools:** Cloud Data Fusion (Wrangler)
* **Orchestration:** Cloud Composer (Airflow)
* **Visualization:** Looker Studio

## Key Features
* **PII Data Security:** Automated masking of salary information and Base64 encoding/hashing of passwords to ensure data privacy during the ETL process.
* **No-Code Transformations:** Implementation of complex data joining and cleaning using Cloud Data Fusion’s visual interface, reducing the need for custom Spark/Dataflow code.
* **Scalable Data Warehousing:** Structured schema design in BigQuery optimized for high-performance analytics.
* **Automated Workflow:** End-to-end orchestration to handle dependencies, ensuring data moves through the pipeline only when previous steps are successful.

## How It Works
### 1. Extraction & Ingestion
A Python script generates synthetic employee records (names, departments, salaries, etc.) and uploads them as CSV files to a specific GCS bucket. This acts as the "Bronze" or landing layer of the data lake.

### 2. Transformation (The "Silver" Layer)
Using Cloud Data Fusion, the pipeline:
* Combines name fields for better readability.
* Applies a mask to the `Salary` column to protect sensitive financial data.
* Hashes `Password` strings to prevent plain-text storage.

### 3. Loading & Visualization (The "Gold" Layer)
The clean data is loaded into BigQuery. Looker Studio connects to these tables to provide interactive dashboards, showing employee distribution by department and job roles.

## Future Enhancements
* Implementing **CI/CD pipelines** for Airflow DAG deployments.
* Adding **Data Quality Checks** using Great Expectations or BigQuery's built-in constraints.
* Integrating **Cloud DLP (Data Loss Prevention)** for advanced sensitive data detection.


