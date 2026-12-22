import sqlite3


ROLES = ("Admin", "ViewOnly")

def get_connection():
    connection = sqlite3.connect("Cyber.db") #database connection
    connection.execute("PRAGMA forign_keys = ON")
    return connection
  
def create_tables():
  connection = get_connection()
  connection.execute("""                       
                     




CREATE TABLE IF NOT EXISTS User  (
     --- a unique identifier for each user ---
    user_id INTEGER PRIMARY KEY AUTOINCREMENT, 
    
    username TEXT NOT NULL UNIQUE COLLATE NOCASE
        CHECK (length(username) BETWEEN 4 AND 30),
    password_hash TEXT NOT NULL
        CHECK (length(password_hash) = 60),
    role TEXT NOT NULL DEFAULT 'ViewOnly'                  
        CHECK (role IN ('Admin' , 'ViewOnly')),
        
     --- check to make sure attempts arent negative numbers ---
    failed_attempts INTEGER NOT NULL DEFAULT 0 
        CHECK (failed_attempts >= 0),
      
    --- tracks first failed login ---
    initial_fail_at TEXT,
    
    is_locked INTEGER NOT NULL DEFAULT 0
        CHECK (is_locked IN (0, 1))

    
   
)               
""")
  
  
  
  
  
  
  
  
  
  
  
  connection.commit()
  connection.close()

print("successfully creation")


