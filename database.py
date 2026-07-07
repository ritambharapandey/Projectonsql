import mysql.connector

class Database:

    def connect(self):
        
        con = mysql.connector.connect(
            host="localhost",

            user="root",
            password="ritambhara@sql28",
            database="garage_db1"
        )
        return con
