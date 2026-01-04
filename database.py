import mysql.connector
class Database:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="credistock3"
        )
        self.cursor = self.conn.cursor(dictionary=True, buffered=True)
    def execute(self, query, params=None):
        self.cursor.execute(query, params)

        # lakukan commit hanya kalau query bukan SELECT
        if query.strip().lower().startswith(("insert", "update", "delete")):
            self.conn.commit()
        return self.cursor

    def fetchone(self):
        return self.cursor.fetchone()
    def fetchall(self):
        return self.cursor.fetchall()
