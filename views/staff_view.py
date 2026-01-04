class StaffView:
    def __init__(self, itemCtrl, saleCtrl, debtCtrl, db):
        self.itemCtrl = itemCtrl
        self.saleCtrl = saleCtrl
        self.debtCtrl = debtCtrl
        self.db = db

    def menu(self, user):
        while True:
            print("\n=== MENU STAFF ===")
            print("1. Tambah Barang Baru")
            print("2. Ubah Barang")
            print("3. Lihat Daftar Barang")
            print("4. Transaksi Penjualan")
            print("5. Pembayaran Hutang")
            print("6. Lihat Daftar Hutang Customer")
            print("0. Logout")

            pilihan = input("Pilih: ")

            if pilihan == "1":
                self.add_item()
            elif pilihan == "2":
                self.update_item()
            elif pilihan == "3":
                self.view_items()
            elif pilihan == "4":
                self.process_sale(user)
            elif pilihan == "5":
                self.pay_debt(user)
            elif pilihan == "6":
                self.view_debts()
            elif pilihan == "0":
                print("\n=== Terimakasih dan sampai jumpa👋 ===\n")
                break

    # ---------------------
    def add_item(self):
        name = input("Nama: ")
        desc = input("Deskripsi: ")
        price = float(input("Harga: "))
        stock = int(input("Stok: "))
        self.itemCtrl.add_item(name, desc, price, stock)
        print("Barang ditambahkan!")

    # ---------------------
    def update_item(self):
        item_id = input("Item ID: ")

        # Ambil data item lama
        item = self.itemCtrl.get_item_by_id(item_id)
        if not item:
            print("Item tidak ditemukan!")
            return

        name = input(f"Nama baru(Kosongkan jika tidak ingin mengubah) [{item['name']}]: ") or item['name']
        desc = input(f"Deskripsi baru(Kosongkan jika tidak ingin mengubah) [{item['description']}]: ") or item['description']

        # Untuk angka, harus dicek manual agar tidak error
        price_input = input(f"Harga baru(Kosongkan jika tidak ingin mengubah) [{item['price']}]: ")
        price = float(price_input) if price_input.strip() != "" else item['price']

        stock_input = input(f"Stok baru(Kosongkan jika tidak ingin mengubah) [{item['stock']}]: ")
        stock = int(stock_input) if stock_input.strip() != "" else item['stock']

        # Update
        self.itemCtrl.update_item(item_id, name, desc, price, stock)
        print("Barang diperbarui!")

    # ---------------------
    def view_items(self):
        items = self.itemCtrl.get_all_items()
        print("="*35, "Data Barang", "="*35)
        print("| {:<5} | {:<15} | {:<16} | {:<11} | {:<20} |" . 
        format("ID", "Nama", "Keterangan", "Harga", "Stok"))
        print("-"*83)
        for i in items:
            print("| {:<5} | {:<15} |  {:<15} |  {:<10} | {:<20} |" . 
            format( i["item_id"], i["name"], i["description"], i["price"], i["stock"] ))
        print("-"*83)

    # ---------------------
    def process_sale(self, user):
        customer_id = int(input("ID Customer: "))
        payment_type = input("Pembayaran (cash/credit): ")
        total = 0

        sale_id = self.saleCtrl.create_sale(user["user_id"], customer_id, payment_type, total)

        while True:
            item_id = int(input("ID Barang: "))
            qty = int(input("Qty: "))

            self.db.execute("SELECT price FROM items WHERE item_id=%s", (item_id,))
            row = self.db.fetchone()
            if row is None:
                print("ID barang tidak ditemukan!")
                return
            price = row["price"]

            subtotal = self.saleCtrl.add_sale_item(sale_id, item_id, qty, price)
            total += subtotal

            lanjut = input("Tambah barang lain? (y/n): ")
            if lanjut.lower() != "y":
                break

        self.db.execute("UPDATE sales SET total_amount=%s WHERE sale_id=%s", (total, sale_id))

        if payment_type == "credit":
            self.debtCtrl.create_debt(sale_id, customer_id, total)

        print("Transaksi selesai!")

    # ---------------------
    def pay_debt(self, user):
        debt_id = int(input("ID Hutang: "))
        amount = float(input("Jumlah bayar: "))
        self.debtCtrl.add_payment(debt_id, amount, user["user_id"])
        print("Pembayaran dicatat!")
    # ---------------------
    def view_debts(self):
        result = self.db.execute("""
            SELECT d.debt_id, u.name AS customer, d.total_debt, d.remaining_debt, d.status, d.due_date
            FROM debts d
            JOIN users u ON d.customer_id = u.user_id
            WHERE d.remaining_debt > 0
        """).fetchall()
        print("="*31, "Data Hutang Customer", "="*31)
        print("| {:<5} | {:<15} | {:<11} | {:<11} | {:<11} | {:<10} |" . 
        format("ID", "Nama Customer", "Total Hutang", "Sisa Hutang", "Status", "Jatuh Tempo"))
        print("-"*84)
        if not result:
            print("| {:^80} |".format("Data Kosong"))
        else:
            for r in result:
                print("| {:<5} | {:<15} | Rp{:<10,.2f} | Rp{:<9,.2f} | {:<11} | {:<11} |" . 
                format(
                    r["debt_id"], r["customer"], 
                    float(r["total_debt"]), 
                    float(r["remaining_debt"]), 
                    r["status"], str(r["due_date"])))
        print("-"*84)
