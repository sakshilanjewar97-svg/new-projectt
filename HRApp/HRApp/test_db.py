import pymysql

conn = pymysql.connect(
    host="localhost",
    user="root",
    password="root",
    database="HRApp"
)

print("Connected successfully")
