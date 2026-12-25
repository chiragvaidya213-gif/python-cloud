import mysql.connector
def db_get_connection():
    db=mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",       
        database="dsa",
        port=3306
    )
    return db
if __name__=="__main__":
    try:
        db_get_connection()
        
        print("database is connected")
    except Exception as e:
        print("database is not connected")
    