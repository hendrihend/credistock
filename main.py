from database import Database
from controllers.auth_controller import AuthController
from controllers.item_controller import ItemController
from controllers.sale_controller import SaleController
from controllers.debt_controller import DebtController

from views.admin_view import AdminView
from views.staff_view import StaffView
from views.customer_view import CustomerView

db = Database()
auth = AuthController(db)   
itemCtrl = ItemController(db)
saleCtrl = SaleController(db)
debtCtrl = DebtController(db)

adminView = AdminView(auth, itemCtrl, saleCtrl, debtCtrl, db)
staffView = StaffView(itemCtrl, saleCtrl, debtCtrl, db)
custView = CustomerView(db)

def main():
    print("=== LOGIN ===")
    username = input("Username: ")
    password = input("Password: ")
    user = auth.login(username, password)

    if not user:
        print("Login gagal!")
        return
    print(f"\nSelamat datang👋, {user['name']} ({user['role']})")

    if user["role"] == "admin":
        adminView.menu()
    elif user["role"] == "staff":
        staffView.menu(user)
    else:
        custView.menu(user)

if __name__ == "__main__":
    main()
