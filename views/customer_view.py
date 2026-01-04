class CustomerView:
    def __init__(self, db):
        self.db = db

    def menu(self, user):
        while True:
            print("\n=== MENU CUSTOMER ===")
            print("1. Lihat Riwayat Pembelian")
            print("2. Lihat Status Hutang")
            print("3. Lihat Profil")
            print("0. Logout")
            pilihan = input("Pilih: ")
            if pilihan == "1":
                self.view_purchase_history(user)
            elif pilihan == "2":
                self.view_debt_status(user)
            elif pilihan == "3":
                self.view_profile(user)
            elif pilihan == "0":
                print("\n=== Terimakasih dan sampai jumpa👋 ===\n")
                break

    # ---------------------
    def view_purchase_history(self, user):
        query = """
        SELECT s.sale_id, s.total_amount, s.date, si.item_id, si.quantity
        FROM sales s
        JOIN sale_items si ON s.sale_id = si.sale_id
        WHERE s.customer_id=%s
        """
        result = self.db.execute(query, (user["user_id"],)).fetchall()
        print("="*26, "Riwayat Pembelian Anda", "="*27)
        print("| {:<5} | {:<14} | {:<20} | {:<11} | {:<11} |" . 
        format("ID", "Total", "Tanggal", "ID Barang", "Kuantitas"))
        print("-"*77)
        for r in result:
            print("| {:<5} | Rp.{:<11,.2f} | {:<20} | {:<11} | {:<11} |" . 
            format(r["sale_id"], r["total_amount"], str(r["date"]), r["item_id"], r["quantity"]))
        print("-"*77)
    # ---------------------
    def view_debt_status(self, user):
        query = """
        SELECT debt_id, total_debt, remaining_debt, status, due_date
        FROM debts
        WHERE customer_id=%s
        """
        result = self.db.execute(query, (user["user_id"],)).fetchall()
        print("="*18, "Status Hutang Anda", "="*19)
        print("| {:<5} | {:<14} | {:<14} | {:<11} | {:<20} |" . 
        format("ID", "Total Hutang", "Sisa Hutang", "Status", "Tanggal Jatuh Tempo"))
        print("-"*75)
        for r in result:
            print("| {:<5} | Rp.{:<11,.2f} | Rp.{:<11,.2f} | {:<11} | {:<20} |" . 
            format(r["debt_id"], r["total_debt"], r["remaining_debt"], r["status"], str(r["due_date"])))
        print("-"*75)
    # ---------------------
    def view_profile(self, user):
        print("\n=== PROFIL ANDA ===")
        print(f"Nama     : {user['name']}")
        print(f"Username : {user['username']}")
        print(f"Alamat   : {user['address']}")
        print(f"Telepon  : {user['phone']}")
