import mysql.connector

choice = input("1. Register  2. Login : ")

if choice == "1":
    

    conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Tisha@123",
    database="msg"
    )

    cursor = conn.cursor()

    username = input("Enter username: ")
    password = input("Enter password: ")

    query = "INSERT INTO users (username, password) VALUES (%s, %s)"

    cursor.execute(query, (username, password))
    conn.commit()

    print("User Registered Successfully")

elif choice == "2":
    conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Tisha@123",
    database="msg"
    )
    username = input("Enter username: ")
    password = input("Enter password: ")

    query = """
    SELECT * FROM users 
    WHERE username=%s AND password=%s
    """
    cursor = conn.cursor()

    cursor.execute(query, (username, password))

    result = cursor.fetchone()

    if result:
        print("Login Successful")
    else:
        print("Invalid Username or Password")