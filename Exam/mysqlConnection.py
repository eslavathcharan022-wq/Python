import mysql.connector

conn = mysql.connector.connect(host="localhost",user="root",password="1234",database="student")

if conn:
    print("database connection successfully done.")
else:
    print("error in connection")    