# def banking_system():
#     balance = 0.0

#     while True:
#         print("\n--- Banking System ---")
#         print("1. Deposit")
#         print("2. Withdraw")
#         print("3. Check Balance")
#         print("4. Exit")

#         choice = input("Enter your choice: ")

#         try:
#             if choice == '1':
#                 amount = float(input("Enter amount to deposit: "))
                
#                 if amount < 0:
#                     print("Error: Cannot deposit negative amount.")
#                 else:
#                     balance += amount
#                     print("Deposited successfully!")

#             elif choice == '2':
#                 amount = float(input("Enter amount to withdraw: "))
                
#                 if amount < 0:
#                     print("Error: Cannot withdraw negative amount.")
#                 elif amount > balance:
#                     print("Error: Insufficient balance.")
#                 else:
#                     balance -= amount
#                     print("Withdrawal successful!")

#             elif choice == '3':
#                 print("Current balance:", balance)

#             elif choice == '4':
#                 print("Thank you for using the banking system.")
#                 break

#             else:
#                 print("Error: Invalid choice.")

#         except ValueError:
#             print("Error: Please enter a valid number.")
# banking_system()
