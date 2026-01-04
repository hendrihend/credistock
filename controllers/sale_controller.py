class SaleController:
    def __init__(self, db):
        self.db = db

    def create_sale(self, user_id, customer_id, payment_type, total):
        query = """
        INSERT INTO sales (user_id, customer_id, payment_type, total_amount)
        VALUES (%s, %s, %s, %s)
        """
        self.db.execute(query, (user_id, customer_id, payment_type, total))
        return self.db.cursor.lastrowid

    def add_sale_item(self, sale_id, item_id, qty, price):
        subtotal = qty * price

        query = """
        INSERT INTO sale_items (sale_id, item_id, quantity, price_at_sale, subtotal)
        VALUES (%s, %s, %s, %s, %s)
        """
        self.db.execute(query, (sale_id, item_id, qty, price, subtotal))

        # kurangi stok
        self.db.execute("UPDATE items SET stock = stock - %s WHERE item_id=%s", (qty, item_id))

        return subtotal
