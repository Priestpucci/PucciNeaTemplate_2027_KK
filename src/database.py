import sqlite3

connection = sqlite3.connect("Cyber.db") #database connection
cursor = connection.cursor() #construct cursor


cursor.execute("""
CREATE TABLE IF NOT EXISTS User  (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT, 
    username TEXT NOT NULL, 
    password_hash TEXT NOT NULL
)               
""")



