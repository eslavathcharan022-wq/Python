import mysql.connector

conn = mysql.connector.connect(host="localhost",user="root",password="1234",database="student")

cursor = conn.cursor()
cursor.execute("create table student_detail(id int primary key auto_increment,name varchar(20),age int)")

print("table is created.")

cursor.execute("alter table student_detail add marks int")

print("alteration of table is done.")
conn.close()