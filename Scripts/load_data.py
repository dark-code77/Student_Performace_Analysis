import pandas as pd
import numpy as np 
from sqlalchemy import create_engine

username="postgres"
password="Abhi123"
host="localhost"
port="5432"
database="student_db"

# Database connection
engine=create_engine(
    f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}"
)


df=pd.read_excel("data/student_analysis.xlsx")
print(df.head())

#load data into sql
df.to_sql(
    "student_analysis",
    engine,
    if_exists='replace',
    index=False
)
print("data load Successful")