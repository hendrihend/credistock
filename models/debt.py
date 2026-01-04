class Debt:
    def __init__(self, debt_id, sale_id, customer_id, total_debt, remaining_debt, status):
        self.debt_id = debt_id
        self.sale_id = sale_id
        self.customer_id = customer_id
        self.total_debt = total_debt
        self.remaining_debt = remaining_debt
        self.status = status
