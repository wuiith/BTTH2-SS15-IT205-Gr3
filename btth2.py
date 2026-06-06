atm_vault_balance = 50000000      
user_account_balance = 10000000   

def display_balances():
    print("\n--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")

def deposit_money(amount):
    global user_account_balance, atm_vault_balance
    
    if amount <= 0:
        print("Số tiền không hợp lệ.")
        return False
        
    user_account_balance += amount
    atm_vault_balance += amount
    return True

def main():
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền (Chưa cấu hình)")
        print("4. Kết thúc giao dịch")
        print("=====================================")
        
        choice = input("Vui lòng chọn giao dịch (1-4): ").strip()
        
        if choice == "1":
            display_balances()
            
        elif choice == "2":
            print("\n--- NẠP TIỀN ---")
            try:
                amount_input = int(input("Nhập số tiền muốn nạp: "))
                if deposit_money(amount_input):
                    print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND.")
            except ValueError:
                print("Vui lòng chỉ nhập số nguyên hợp lệ!")
                
        elif choice == "3":
            print("\nChức năng Rút tiền đang được phát triển...")
            
        elif choice == "4":
            print("\nCảm ơn quý khách đã sử dụng dịch vụ!")
            break
            
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại từ 1 đến 4.")

if __name__ == "__main__":
    main()