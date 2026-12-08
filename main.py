from bank import Bank, BankError


def show_menu():
    print("\n===== BANK SİSTEMİ =====")
    print("1. Yeni hesab aç")
    print("2. Pul mədaxil et")
    print("3. Pul məxaric et")
    print("4. Balansa bax")
    print("5. Əməliyyat tarixçəsi")
    print("0. Çıxış")


def main():
    bank = Bank("Mənim Bankım")

    while True:
        show_menu()
        choice = input("Seçim edin: ").strip()

        try:
            if choice == "1":
                owner = input("Ad Soyad: ").strip()
                balance = input("Başlanğıc məbləğ (boş = 0): ").strip() or 0
                account = bank.open_account(owner, float(balance))
                print(f"Hesab açıldı. Hesab nömrəsi: {account.account_number}")

            elif choice == "2":
                number = input("Hesab nömrəsi: ").strip()
                amount = input("Mədaxil məbləği: ").strip()
                balance = bank.deposit(number, amount)
                print(f"Uğurlu! Yeni balans: {balance:.2f} AZN")

            elif choice == "3":
                number = input("Hesab nömrəsi: ").strip()
                amount = input("Məxaric məbləği: ").strip()
                balance = bank.withdraw(number, amount)
                print(f"Uğurlu! Yeni balans: {balance:.2f} AZN")

            elif choice == "4":
                number = input("Hesab nömrəsi: ").strip()
                print(bank.get_account(number))

            elif choice == "5":
                number = input("Hesab nömrəsi: ").strip()
                history = bank.get_account(number).history()
                if not history:
                    print("Hələ əməliyyat yoxdur.")
                for t in history:
                    print(f"{t['tarix']} | {t['nov']:8} | {t['mebleg']:>10.2f} | Balans: {t['balans']:.2f}")

            elif choice == "0":
                print("Sağ olun!")
                break

            else:
                print("Yanlış seçim.")

        except BankError as e:
            print(f"Xəta: {e}")
        except ValueError:
            print("Xəta: Məbləğ rəqəm olmalıdır.")


if __name__ == "__main__":
    main()
