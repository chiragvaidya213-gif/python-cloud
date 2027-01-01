import pandas as panda
from sqlalchemy import create_engine
engine=create_engine("mysql+pymysql://root:root@localhost:3306/devops")

    
print("database is connected")
query="select * from student"
df=panda.read_sql(query,engine)
print(df)