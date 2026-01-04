class AdminView:
    def __init__(self, authCtrl, itemCtrl, saleCtrl, debtCtrl, db):
        self.auth = authCtrl
        self.itemCtrl = itemCtrl
        self.saleCtrl = saleCtrl
        self.debtCtrl = debtCtrl
        self.db = db

    def menu(self):
        while True:
            print("\n=== MENU UTAMA ADMIN ===")
            print("1. Kelola User")
            print("2. Kelola Barang")
            print("3. Laporan Penjualan")
            print("4. Laporan Stok Barang")
            print("5. Laporan Hutang Customer")
            print("0. Logout")

            pilihan = input("Pilih menu: ")

            if pilihan == "1":
                self.manage_users()
            elif pilihan == "2":
                self.manage_items()
            elif pilihan == "3":
                self.report_sales()
            elif pilihan == "4":
                self.report_stock()
            elif pilihan == "5":
                self.report_debts()
            elif pilihan == "0":
                print("\n=== Terimakasih dan sampai jumpa👋 ===\n")
                break
            else:
                print("Pilihan tidak valid!")

    # ------------------
    # MENU: Kelola User
    # ------------------
    def manage_users(self):
        while True:
            print("\n=== MENU KELOLA USER 👤 ===")
            print("1. Tambah User")
            print("2. Lihat User")
            print("3. Ubah User")
            print("4. Hapus User")
            print("0. Kembali")

            pilih = input("Pilih: ")

            if pilih == "1":
                username = input("Username: ")
                password = input("Password: ")
                role = input("Role (admin/staff/customer): ")
                name = input("Nama: ")
                address = input("Alamat: ")
                phone = input("No Hp: ")

                query = """
                INSERT INTO users (username, password_hash, role, name, address, phone)
                VALUES (%s, %s, %s, %s, %s, %s)
                """
                self.db.execute(query, (username, password, role, name, address, phone))
                print("User berhasil dibuat!")

            elif pilih == "2":
                result = self.db.execute("SELECT user_id, username, role, name, address, phone FROM users").fetchall()
                print("="*43, "Data Users", "="*43)
                print("| {:<5} | {:<15} | {:<16} | {:<11} | {:<20} | {:<12} |".format("ID", "Nama", "Username", "Role", "Address", "Phone"))
                print("-"*98)
                for r in result:
                    print("| {:<5} | {:<15} |  {:<15} |  {:<10} | {:<20} | {:<10} |".format(r["user_id"], r["name"], r["username"], r["role"], r["address"], str(r["phone"]) ))
                print("-"*98)

            elif pilih == "3":
                uid = input("Masukkan User ID yang akan diubah: ")

                # Cek apakah user ada
                cek = self.db.execute("SELECT * FROM users WHERE user_id=%s", (uid,)).fetchone()
                if not cek:
                    print("User tidak ditemukan!")
                    return self.manage_users()

                print("Kosongkan jika tidak ingin mengubah field.")
                username = input(f"Username [{cek['username']}]: ") or cek['username']
                password = input("Password (baru / kosongkan jika tidak diganti): ") or cek['password_hash']
                role = input(f"Role [{cek['role']}]: ") or cek['role']
                name = input(f"Nama [{cek['name']}]: ") or cek['name']
                address = input(f"Alamat [{cek['address']}]: ") or cek['address']
                phone = input(f"No HP [{cek['phone']}]: ") or cek['phone']

                query = """
                    UPDATE users
                    SET username=%s, password_hash=%s, role=%s, name=%s, address=%s, phone=%s
                    WHERE user_id=%s
                """
                self.db.execute(query, (username, password, role, name, address, phone, uid))
                print("User berhasil diupdate!")

            elif pilih == "4":
                uid = input("User ID: ")
                if not self.auth.get_user_by_id(uid):
                    print("User tidak ditemukan!")
                    return self.manage_users()
                else:
                    konfirmasi = input("Yakin ingin menghapus user ini? (y/n): ")
                    if konfirmasi.lower() == 'n':
                        print("=== (Penghapusan dibatalkan.) ===")
                        return self.manage_users()
                    elif konfirmasi.lower() == 'y':
                        self.db.execute("DELETE FROM users WHERE user_id=%s", (uid,))
                        print("=== (User dihapus!) ===")
                    elif konfirmasi.lower() not in ['y', 'n']:
                        print("Pilihan tidak valid! Silahkan pilih (y) atau (n).")
            elif pilih == "0":
                break
            else:
                print("Pilihan tidak valid!")

    # ------------------
    # MENU: Kelola Barang
    # ------------------
    def manage_items(self):
        while True:
            print("\n=== MENU KELOLA BARANG 📦 ===")
            print("1. Tambah Barang")
            print("2. Edit Barang")
            print("3. Lihat Semua Barang")
            print("4. Hapus Barang")
            print("0. Kembali")
            pilih = input("Pilih: ")

            if pilih == "1":
                name = input("Nama: ")
                desc = input("Deskripsi: ")
                price = float(input("Harga: "))
                stock = int(input("Stok: "))
                self.itemCtrl.add_item(name, desc, price, stock)
                print("Barang berhasil ditambahkan!")

            elif pilih == "2":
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

            elif pilih == "3":
                items = self.itemCtrl.get_all_items()
                print("="*35, "Data Barang", "="*35)
                print("| {:<5} | {:<15} | {:<16} | {:<11} | {:<20} |".format("ID", "Nama", "Keterangan", "Harga", "Stok"))
                print("-"*83)
                for i in items:
                    print("| {:<5} | {:<15} |  {:<15} |  {:<10} | {:<20} |". format( i["item_id"], i["name"], i["description"], i["price"], i["stock"] ))
                print("-"*83)

            elif pilih == "4":
                item_id = input("Item ID yang akan dihapus: ")
                if not self.itemCtrl.get_item_by_id(item_id):
                    print("=== (Item tidak ditemukan!) ===")
                    return self.manage_items()
                else:
                    konfirmasi = input("Yakin ingin menghapus barang ini? (y/n): ")
                    if konfirmasi.lower() == 'n':
                        print("=== (Penghapusan dibatalkan.) ===")
                        return self.manage_items()
                    elif konfirmasi.lower() == 'y':
                        self.db.execute("DELETE FROM items WHERE item_id=%s", (item_id,))
                        print("=== (Barang dihapus!) ===")
                    elif konfirmasi.lower() not in ['y', 'n']:
                        print("Pilihan tidak valid! Silahkan pilih (y) atau (n).")
            elif pilih == "0":
                break
            else:
                print("Pilihan tidak valid!")

    # ------------------
    # LAPORAN PENJUALAN
    # ------------------
    def report_sales(self):
        query = """
        SELECT s.sale_id, u.name AS staff, c.name AS customer, s.payment_type, s.total_amount, s.date
        FROM sales s
        LEFT JOIN users u ON s.user_id = u.user_id
        LEFT JOIN users c ON s.customer_id = c.user_id
        """
        result = self.db.execute(query).fetchall()
        print("="*40, "Laporan Penjualan ✍️ ", "="*40)
        print("| {:<5} | {:<15} | {:<16} | {:<11} | {:<11} | {:<20} |" .
              format("ID", "Petugas", "Customer", "Jenis Pembayaran", "Total", "Tanggal"))
        print("-"*101)
        for r in result:
            print("| {:<5} | {:<15} | {:<16} | {:<15} | {:<11} | {:<20} |" .
            format(r["sale_id"], r["staff"], r['customer'], r["payment_type"], r["total_amount"], str(r["date"]) ))
        print("-"*101)

    # ------------------
    # LAPORAN STOK
    # ------------------
    def report_stock(self):
        result = self.db.execute("SELECT name, price, stock FROM items").fetchall()
        print("="*8, "Laporan Stok Barang ✍️ ", "="*10)
        print("| {:<20} | {:<7} | {:<5} |" . 
        format("Nama Barang", "Harga", "Stok") )
        print("-"*42)
        for r in result:
            print("| {:<20} | {:<5} | {:<5} |" . 
            format(r["name"], r["price"], r["stock"]))
        print("-"*42)

    # ------------------
    # LAPORAN HUTANG
    # ------------------
    def report_debts(self):
        query = """
        SELECT d.debt_id, u.name AS customer, d.total_debt, d.remaining_debt, d.status
        FROM debts d
        JOIN users u ON d.customer_id = u.user_id
        """
        result = self.db.execute(query).fetchall()
        print("="*22, "Laporan Hutang Customer ✍️ ", "="*24)
        print("| {:<5} | {:<15} | {:<16} | {:<11} | {:<11} |" . 
        format("ID", "Nama Customer", "Total Hutang", "Sisa Hutang", "Status"))
        print("-"*74)
        if not result:
            print("| {:<68} |".format("Data Kosong."))
        else:
            for r in result:
                print("| {:<5} | {:<15} | {:<16} | {:<11} | {:<11} |" . 
                format(r["debt_id"], r["customer"], r["total_debt"], r["remaining_debt"], r["status"]))
        print("-"*74)
