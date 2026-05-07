import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Tisha@123",
    database="msg"
)

cursor = conn.cursor()

sender = "vaidehi"
receiver = "rahul"
message = "Hello"

query = """
INSERT INTO messages (sender, receiver, message)
VALUES (%s, %s, %s)
"""

cursor.execute(query, (sender, receiver, message))
conn.commit()

print("Message Sent")