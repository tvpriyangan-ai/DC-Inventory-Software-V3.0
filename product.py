import mysql.connector
con=mysql.connector.connect(
    host="localhost",
    user="root",

password="AMBITIOn077",
database="mydb"
)

cursor=con.cursor()

print("Database Connected Successfully")