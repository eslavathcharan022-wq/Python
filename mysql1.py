import mysql.connector

# Connect to MySQL
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234"
)

if con.is_connected():
    print("successful connection")
