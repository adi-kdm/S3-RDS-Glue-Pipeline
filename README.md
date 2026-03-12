# Data Ingestion from S3 to RDS with Fallback to AWS Glue using Dockerized Python Application :-

## Objective :
Develop a Dockerized Python application that automates the process of:

- Reading data from an Amazon S3 bucket
- Pushing it to an RDS (MySQL-compatible) database
- Automatically falling back to AWS Glue if the RDS database is unavailable or the push operation fails

This project demonstrates integration of multiple AWS services such as **Amazon S3**, **Amazon RDS**, and **AWS Glue**, along with **Docker containerization**.

---

# Architecture / Data Flow :

S3 (CSV File)  
⬇  
Python Script (Docker Container)  
⬇  
Attempt Insert → Amazon RDS (MySQL)  

If RDS Fails  
⬇  
Fallback → AWS Glue Data Catalog Table  

```
S3 → Python App → RDS
            ↓
        AWS Glue (Fallback)
```

---

# AWS Services Used :

### Amazon S3
Stores the CSV dataset used for ingestion.

### Amazon RDS
MySQL-compatible relational database used for storing the processed data.

### AWS Glue
Used as a fallback system when the RDS upload fails. It creates a table in the **Glue Data Catalog** referencing the S3 dataset.

### Docker
Used to package the Python application and run it consistently across environments.

---

# Project Structure :

```
S3-RDS-Glue-Pipeline/
│
├── app.py
├── Dockerfile
├── requirements.txt
├── README.md
└── data/
    └── employee.csv
```

---

# Python Script Workflow (`app.py`) :

The Python script performs the following tasks:

1. Connects to **Amazon S3**
2. Downloads a CSV dataset
3. Reads the dataset using **pandas**
4. Attempts to connect to **Amazon RDS**
5. Inserts records into the MySQL table
6. If the RDS connection fails:
   - Connects to **AWS Glue**
   - Creates a table in the **Glue Data Catalog**
   - Registers the S3 dataset location

---

# Python Dependencies :

Create a file named **requirements.txt**

```
boto3
pandas
sqlalchemy
pymysql
```

Install dependencies locally (optional)

```
pip install -r requirements.txt
```

---

# Docker Configuration :

Create a file named **Dockerfile**

```
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

CMD ["python","app.py"]
```

---

# Build Docker Image :

```
docker build -t s3-rds-glue-app .
```

---

# Run Docker Container :

Run the container by passing AWS credentials and configuration variables.

```
docker run \
-e AWS_ACCESS_KEY_ID=YOUR_KEY \
-e AWS_SECRET_ACCESS_KEY=YOUR_SECRET \
-e AWS_DEFAULT_REGION=ap-south-1 \
-e S3_BUCKET_NAME=your-bucket-name \
-e CSV_FILE_KEY=data/employee.csv \
-e RDS_HOST=your-rds-endpoint \
-e RDS_USER=admin \
-e RDS_PASSWORD=password \
-e RDS_DB_NAME=employees \
-e RDS_TABLE_NAME=employee_data \
-e GLUE_DB_NAME=employee_glue_db \
-e GLUE_TABLE_NAME=employee_table \
-e GLUE_S3_LOCATION=s3://your-bucket-name/data/ \
s3-rds-glue-app
```

---

# Configuration Parameters :

| Parameter | Description |
|-----------|-------------|
| S3_BUCKET_NAME | Name of S3 bucket |
| CSV_FILE_KEY | Path to CSV file in S3 |
| RDS_HOST | RDS endpoint |
| RDS_USER | RDS database username |
| RDS_PASSWORD | RDS password |
| RDS_DB_NAME | Database name |
| RDS_TABLE_NAME | Table name for inserting records |
| GLUE_DB_NAME | AWS Glue database name |
| GLUE_TABLE_NAME | Glue catalog table name |
| GLUE_S3_LOCATION | S3 dataset location |

---

# Expected Output :

### Case 1: Successful RDS Insert
- Data is inserted into the **RDS MySQL table**
- Container logs show successful database upload

Example:

```
CSV Data Loaded
Connected to RDS
Data successfully inserted into RDS
```

---

### Case 2: RDS Failure (Fallback Triggered)

- RDS connection fails
- AWS Glue creates a table
- S3 dataset is registered in Glue Data Catalog

Example:

```
RDS connection failed
Triggering AWS Glue fallback
Glue table created successfully
```

---

# Screenshots :
Include screenshots of:

### 1. RDS Table Records
Screenshot showing inserted records inside MySQL database.

![](/img/RDS_Data.png)

### 2. AWS Bucket With CSV File
Screenshot showing here have Bucket and inside have CSV File

![](/img/Bucket_With_CSV.png)

### 3. Glue Job Status
Screenshot showing job status **Succeeded / Running**

![](/img/Glue_Run_Job.png)

---


# Challenges Faced :

Some common challenges during this project include:

- RDS connectivity issues
- IAM permission errors for Glue
- Docker environment configuration
- Handling fallback logic when RDS fails

---

# Learning Outcomes :

After completing this project you will understand:

- AWS data pipeline architecture
- Integration between S3, RDS, and Glue
- Data ingestion using Python
- Containerization with Docker
- Error handling and fallback mechanisms in cloud systems

---

