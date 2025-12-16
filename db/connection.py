import sqlite3

DB_PATH = "/mnt/c/Users/User/databases/meal.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

# import mysql.connector

# def get_connection():
#     return mysql.connector.connect(
#         host="localhost",
#         user="user",
#         password="password",
#         database="meal"
#     )
