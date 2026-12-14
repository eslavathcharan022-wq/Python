import mysql.connector

def convertToBinary(filename):
    with open(filename,'rb') as file:
        binaryData = file.read()
        return binaryData
    
conn = mysql.connector.connect(host="localhost",user="root",password="1234",database="student")

cursor = conn.cursor()

# cursor.execute("create table files(id int primary key,name varchar(20),file_data longblob)")
# print("table is created.")

sql = "insert into files(id,name,file_data)values(%s,%s,%s)"
file_path = "D:\Python\Exam\moon.jpg"
binary_data = convertToBinary(file_path)
data_tuple = (3,"Myfile",binary_data)

cursor.execute(sql,data_tuple)
conn.commit()

print("File inserted successfully.")
cursor.close()
conn.close()
