import mysql.connector
db = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    password = '',
    database = 'mydb'
)

mycursor = db.cursor()
sql = "UPDATE name SET l_name = %s WHERE f_name = %s AND l_name = %s"
values = ("Sharma", "Dhruv", "Patel")
mycursor.execute(sql,values)

db.commit()
print(mycursor.rowcount, "records updated")
mycursor.close()
db.close()