class ItemController:
    def __init__(self, db):
        self.db = db

    def add_item(self, name, desc, price, stock):
        query = """
        INSERT INTO items (name, description, price, stock)
        VALUES (%s, %s, %s, %s)
        """
        self.db.execute(query, (name, desc, price, stock))

    def get_item_by_id(self, item_id):
        query = "SELECT * FROM items WHERE item_id=%s"
        result = self.db.execute(query, (item_id,)).fetchone()
        return result

    def update_item(self, item_id, name, desc, price, stock):
        query = "UPDATE items SET name=%s, description=%s, price=%s, stock=%s WHERE item_id=%s"
        self.db.execute(query, (name, desc, price, stock, item_id))

    def get_all_items(self):
        query = "SELECT * FROM items"
        return self.db.execute(query).fetchall()
