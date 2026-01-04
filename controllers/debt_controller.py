from datetime import datetime, timedelta

class DebtController:
    def __init__(self, db):
        self.db = db

    def create_debt(self, sale_id, customer_id, total, credit_term=7):
        # generate due_date otomatis
        due_date = datetime.now().date() + timedelta(days = credit_term)
        query = """
        INSERT INTO debts (sale_id, customer_id, total_debt, remaining_debt, credit_term, due_date, status)
        VALUES (%s, %s, %s, %s, %s, %s, 'unpaid')
        """
        self.db.execute(query, (sale_id, customer_id, total, total, credit_term, due_date))

    def add_payment(self, debt_id, amount, staff_id):
        query = """
        INSERT INTO debt_payments (debt_id, amount, staff_id)
        VALUES (%s, %s, %s)
        """
        self.db.execute(query, (debt_id, amount, staff_id))

        # kurangi remaining_debt
        self.db.execute("""
            UPDATE debts 
            SET remaining_debt = remaining_debt - %s,
                status = CASE 
                            WHEN remaining_debt - %s <= 0 THEN 'paid'
                            ELSE 'partial'
                         END
            WHERE debt_id=%s
        """, (amount, amount, debt_id))
