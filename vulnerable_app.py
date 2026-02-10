import sqlite3

def get_user_data(username):
    # Intentional Vulnerability: SQL Injection (CWE-89)
    # This is a SECURITY CRITICAL issue that should fail the gate.
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    
    # BAD: Direct string concatenation of user input into SQL
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    
    cursor.execute(query)
    return cursor.fetchall()

def infinite_recursion(n):
    # Intentional Bug: Infinite Recursion (Reliability Issue)
    # This will cause a StackOverflowError
    return infinite_recursion(n)
