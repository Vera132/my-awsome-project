balance = 500.00         # Starting balance in GHC
transfer_limit = 2000.00 # Max allowed per transaction

# Step 1: USSD Dial Verification
attempts = 0
while attempts < 3:
    ussd = input("Dial USSD code: ")
    if ussd.strip() == "*170#":
        break
    else:
        print("Invalid USSD code. Please try again.")
        attempts += 1

if attempts == 3:
    print("Too many incorrect attempts.")
    exit()

# Step 2: Main Menu Options
options = {
    "1": "Transfer Money",
    "2": "MomoPay and Pay utility bill",
    "3": "Airtime and bundles",
    "4": "Allow cash out",
    "5": "Other options",
    "6": "My Wallet",
    "7": "Just4U(offers for you)"
}

# Step 3: Transfer Money Sub-options
option2 = {
    "1": "Momo user",
    "2": "Non momo user",
    "3": "Send with care",
    "4": "Favorite",
    "5": "Other Network",
    "6": "Bank"
}

running = True

while running:
    print("Mobile Money Menu ")
    for key, value in options.items():
        print(f"{key}. {value}")

    choice = input("Select an option: ")

    if choice.isdigit() and choice in options:
        print(f"You selected: {options[choice]}")

        # Option 1: Transfer Money
        if choice == "1":
            while True:
                print(" Transfer Money ")
                for key, value in option2.items():
                    print(f"{key}. {value}")

                transfer_type = input("Select transfer type: ")

                if transfer_type.isdigit() and transfer_type in option2:
                    if transfer_type == "1":
                        # Mobile number input with 3 attempts
                        attempts = 0
                        while attempts < 3:
                            choice2 = input("Enter mobile number: ")
                            if not choice2.isdigit() or len(choice2) != 10:
                                print("Invalid Mobile Number, Please try again.")
                                attempts += 1
                            else:
                                break

                        if attempts == 3:
                            print("The maximum amount of allowed retries has been exceeded.")
                            running = False
                            break

                        confirm_number = input("Confirm mobile number: ")
                        if not confirm_number.isdigit():
                            print("Invalid Mobile Number, Please try again.")
                            continue
                        elif choice2 != confirm_number:
                            print("Numbers do not match.")
                            continue

                        # Amount input with 3 attempts and balance check
                        amount_attempts = 0
                        amount = None
                        while amount_attempts < 3:
                            amount_input = input("Enter amount: ")
                            if not amount_input.isdigit():
                                print("Invalid amount, Please try again.")
                                amount_attempts += 1
                                continue

                            amount = float(amount_input)
                            
                            if amount > transfer_limit:
                                print(f"Transfer amount exceeds limit of GHC{transfer_limit}.")
                                amount_attempts += 1
                            elif amount > balance:
                                print("Insufficient funds.")
                                amount_attempts += 1
                            else:
                                break

                        if amount_attempts == 3:
                            print("The maximum amount of allowed retries has been exceeded.") 
                            running = False
                            break

                        reference = input("Enter reference: ")
                        print(f"You are sending GHC{amount:.2f} to {confirm_number}")

                        # MoMo PIN input with 3 attempts
                        correct_pin = "1234"
                        pin_attempts = 0
                        while pin_attempts < 3:
                            pin = input("Enter Momo pin: ")
                            if pin == correct_pin:
                                balance -= amount  # Deduct from balance
                                print("Sent successfully ")
                                print(f"New balance: GHC{balance:.2f}")
                                running = False
                                break
                            else:
                                pin_attempts += 1
                                if pin_attempts < 3:
                                    print("Wrong Momo pin, try again.")
                                else:
                                    print("Too many incorrect PIN attempts, Pin blocked.")
                                    running = False

                        break  # Exit after transaction

                    else:
                        print(f"You selected transfer type: {option2[transfer_type]}")
                        break
                else:
                    print("Incorrect choice, try again")

