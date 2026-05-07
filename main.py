from fastapi import FastAPI, Form
import mysql.connector
from ai import suggest_reply


app = FastAPI()


@app.post("/register")
def register(username: str = Form(...), password: str = Form(...)):

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Tisha@123",
        database="msg"
    )

    cursor = conn.cursor()

    query = "INSERT INTO users (username, password) VALUES (%s, %s)"

    cursor.execute(query, (username, password))
    conn.commit()

    return {"message": "User Registered Successfully"}


@app.post("/login")
def login(username: str = Form(...), password: str = Form(...)):

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Tisha@123",
        database="msg"
    )

    cursor = conn.cursor()

    query = """
    SELECT * FROM users 
    WHERE username=%s AND password=%s
    """

    cursor.execute(query, (username, password))

    result = cursor.fetchone()

    if result:
        return {"message": "Login Successful"}
    else:
        return {"message": "Invalid Username or Password"}

@app.post("/send")
def send_message(
    sender: str = Form(...),
    receiver: str = Form(...),
    message: str = Form(...)
    ):

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Tisha@123",
        database="msg"
    )

    cursor = conn.cursor()

    query = """
    INSERT INTO messages (sender, receiver, message)
    VALUES (%s,%s,%s)
    """

    cursor.execute(query, (sender, receiver, message))
    conn.commit()

    return {"message": "Message Sent"}
@app.get("/messages")
def get_messages(user1: str, user2: str):

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Tisha@123",
        database="msg"
    )

    cursor = conn.cursor()

    query = """
    SELECT id, sender, receiver, message, timestamp
    FROM messages
    WHERE (sender=%s AND receiver=%s)
    OR (sender=%s AND receiver=%s)
    ORDER BY timestamp
    """

    cursor.execute(query, (user1, user2, user2, user1))

    messages = cursor.fetchall()

    return {"messages": messages}

@app.get("/users")
def get_users(current_user: str):

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Tisha@123",
        database="msg"
    )

    cursor = conn.cursor()

    query = """
    SELECT username 
    FROM users 
    WHERE username != %s
    """

    cursor.execute(query, (current_user,))
    users = cursor.fetchall()

    return {"users": users}

@app.delete("/delete/{msg_id}")
def delete_message(msg_id: int):

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Tisha@123",
        database="msg"
    )

    cursor = conn.cursor()

    query = "DELETE FROM messages WHERE id=%s"

    cursor.execute(query, (msg_id,))
    conn.commit()

    return {"message": "Deleted"}

@app.put("/edit")
def edit_message(msg_id: int = Form(...), new_msg: str = Form(...)):

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Tisha@123",
        database="msg"
    )

    cursor = conn.cursor()

    query = """
    UPDATE messages 
    SET message=%s 
    WHERE id=%s
    """

    cursor.execute(query, (new_msg, msg_id))
    conn.commit()

    return {"message": "Updated"}




@app.post("/suggest")
def suggest(message: str = Form(...), tone: str = Form(...)):

    reply = suggest_reply(message, tone)

    return {"reply": reply}