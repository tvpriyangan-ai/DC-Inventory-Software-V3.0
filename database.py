import mysql.connector

con = mysql.connector.connect(
    host="127.0.0.1",
    port=3306,
    user="root",
    password="AMBITIOn077",
    database="dc_stock_v2"
)

cursor = con.cursor()

#print("Database Connected Successfully")