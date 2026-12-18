
import mysql.connector
from getpass import getpass

password = getpass("Enter pharmacy_app password: ")

try:
    con = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="pharmacy_app",
        password=password,
        database="pharmacy_db"
    )

    print("SUCCESS! Python connected to MySQL.")

    cursor = con.cursor()
    cursor.execute("SHOW TABLES")

    for table in cursor.fetchall():
        print(table[0])

    cursor.close()
    con.close()

except mysql.connector.Error as e:
    print("Connection error:", e)
