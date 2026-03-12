import boto3
import pandas as pd
from io import StringIO
from sqlalchemy import create_engine

# configuration
bucket_name = "my-3rd-project"
file_key = "employees.csv"

# create S3 client
s3 = boto3.client('s3')

# read file from S3
response = s3.get_object(Bucket=bucket_name, Key=file_key)

csv_content = response['Body'].read().decode('utf-8')

# convert to pandas dataframe
df = pd.read_csv(StringIO(csv_content))

print("CSV Data:")
print(df)

# RDS configuration
db_user = "admin"
db_password = "password123"
db_host = "employee-db.cb4cgiqyu9d2.ap-south-1.rds.amazonaws.com"
db_name = "companydb"

try:
    # create database connection
    engine = create_engine(
        f"mysql+pymysql://{db_user}:{db_password}@{db_host}/{db_name}"
    )

    # insert dataframe into database
    df.to_sql("employees", con=engine, if_exists="replace", index=False)

    print("Data successfully inserted into RDS!")

except Exception as e:
    print("RDS connection failed!")
    print(e)

    # trigger Glue job
    glue = boto3.client('glue')

    response = glue.start_job_run(
        JobName='s3-glue-job'
    )

    print("Glue Job Started:", response['JobRunId'])