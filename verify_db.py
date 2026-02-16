import sqlite3
import pandas as pd

conn=sqlite3.connect("company.db")
df = pd.read_sql("Select * from employees" , conn)

print(df)
conn.close()