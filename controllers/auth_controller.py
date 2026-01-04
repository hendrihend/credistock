class AuthController:
    def __init__(self, db):
        self.db = db

    def login(self, username, password):
        query = "SELECT * FROM users WHERE username=%s AND password_hash=%s"
        result = self.db.execute(query, (username, password)).fetchone()
        return result
    
    def get_user_by_id(self, user_id):
        query = "SELECT * FROM users WHERE user_id=%s"
        result = self.db.execute(query, (user_id,)).fetchone()
        return result
