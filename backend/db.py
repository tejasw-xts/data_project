import mysql.connector
from mysql.connector import pooling

dbconfig = {
    "user": "root",
    "password": "root",
    "host": "localhost",
    "database": "data_project_db",
}
connection_pool = pooling.MySQLConnectionPool(pool_name="mypool",
                                              pool_size=5,
                                              **dbconfig)

def get_conn():
    return connection_pool.get_connection()

print("db.py loaded ✅")