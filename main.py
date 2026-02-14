from fastapi import FastAPI
import pymysql

app = FastAPI()

# Database connection
db = pymysql.connect(
    host="localhost",
    user="chatuser",
    password="Strong@Pass123",   # use your real password
    database="e2ee_chat",
    cursorclass=pymysql.cursors.DictCursor
)

@app.get("/")
def home():
    return {"status": "E2EE Server Alive"}

@app.get("/users")
def get_users():
    with db.cursor() as cursor:
        cursor.execute("SELECT user_id, username, created_at FROM users")
        users = cursor.fetchall()
    return {"users": users}

