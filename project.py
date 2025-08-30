# options = ["1.Transfer Money" , "2. MomoPay and Pay iuytbill" , " 3.Airtime and bundles" ,"4.Allow cash out", "5. Financial services" , " 6.My wallet" , "7. Just4U"]
# option2 = ["1. Momo user" , "2. Non momo user" , "3.Send with care" , "4.Favorite" , "5.Other Network" , "6.Bank account" , "7.Choose cross border network" , "0.Back"]
# # print(options)

# for list in options:
#   print(list)

# # option1 = options[0]
# # print(option1)
# Choice = input("Select an option: ")
# # Choice2 = input("Enter mobile number")

# if Choice == "1":
#   print(option2)
#   for list in option2:
#     print(list)


# transfer_type = input("Select transfer type: ")

# if transfer_type =="1":
#   Choice2 = input("Enter mobile number")

# confirm_number = input("Confirm mobile number")
# # print(confirm_number)

# if Choice2 == confirm_number:
#  amount = input("Enter amount: ")

# reference = input("Enter reference: ")

# print(f"You are sending GHC{amount} to {confirm_number}")
# correct_pin = "1234"
# pin = input("Enter Momo pin: ")


# if pin == correct_pin:
#   print("Sent successfully")
# else:
#    print("Wrong Momo pin")  






# options = {
#     "1": "Transfer Money",
#     "2": "MomoPay and Pay utility bill",
#     "3": "Airtime and bundles",
#     "4": "Allow cash out",
#     "5": "Other options"
# }

# option2 = {
#     "1": "Momo user",
#     "2": "Non momo user",
#     "3": "Send with care",
#     "4": "Favorite",
#     "5": "Other Network",
#     "6": "Bank"
# }

# Display main options
# for key, value in options.items():
#     print(f"{key}. {value}")

# choice = input("Select an option: ")

# if choice.isdigit() and choice in options:
#     print(f"You selected: {options[choice]}")

#     if choice == "1":
#         # Display second set of options
#         for key, value in option2.items():
#             print(f"{key}. {value}")

#         transfer_type = input("Select transfer type: ")

#         if transfer_type.isdigit() and transfer_type in option2:
#             if transfer_type == "1":
#                 choice2 = input("Enter mobile number: ")
#                 confirm_number = input("Confirm mobile number: ")

#                 if choice2 == confirm_number:
#                     amount = input("Enter amount: ")
#                     reference = input("Enter reference: ")

#                     print(f"You are sending GHC{amount} to {confirm_number}")
#                     correct_pin = "1234"
#                     pin = input("Enter Momo pin: ")

#                     if pin == correct_pin:
#                         print("Sent successfully")
#                     else:
#                         print("Wrong Momo pin")
#                 else:
#                     print("Numbers do not match")
#             else:
#                 print(f"You selected transfer type: {option2[transfer_type]}")
#         else:
#             print("Invalid transfer type selected.")
# else:
#     print("Invalid option selected. Please enter a digit corresponding to the options.")





# options = {
#     "1": "Transfer Money",
#     "2": "MomoPay and Pay utility bill",
#     "3": "Airtime and bundles",
#     "4": "Allow cash out",
#     "5": "Other options"
# }

# option2 = {
#     "1": "Momo user",
#     "2": "Non momo user",
#     "3": "Send with care",
#     "4": "Favorite",
#     "5": "Other Network",
#     "6": "Bank"
# }

# Display main options
# for key, value in options.items():
#     print(f"{key}. {value}")

# choice = input("Select an option: ")

# if choice.isdigit() and choice in options:
#     print(f"You selected: {options[choice]}")

#     if choice == "1":
#         # Display second set of options
#         for key, value in option2.items():
#             print(f"{key}. {value}")

#         transfer_type = input("Select transfer type: ")

#         if transfer_type.isdigit() and transfer_type in option2:
#             if transfer_type == "1":
#                 choice2 = input("Enter mobile number: ")
#                 confirm_number = input("Confirm mobile number: ")

#                 if choice2 == confirm_number:
#                     amount = input("Enter amount: ")
#                     reference = input("Enter reference: ")

#                     print(f"You are sending GHC{amount} to {confirm_number}")
#                     correct_pin = "1234"
#                     pin = input("Enter Momo pin: ")

#                     if pin == correct_pin:
#                         print("Sent successfully")
#                     else:
#                         print("Wrong Momo pin")
#                 else:
#                     print("Numbers do not match")
#             else:
#                 print(f"You selected transfer type: {option2[transfer_type]}")
#         else:
#             print("Invalid transfer type selected.")
# else:
#     print("Invalid option selected. Please enter a digit corresponding to the opti0on")

options = {
    "1": "Transfer Money",
    "2": "MomoPay and Pay utility bill",
    "3": "Airtime and bundles",
    "4": "Allow cash out",
    "5": "Other options"
}

option2 = {
    "1": "Momo user",
    "2": "Non momo user",
    "3": "Send with care",
    "4": "Favorite",
    "5": "Other Network",
    "6": "Bank"
}

# Display main options
for key, value in options.items():
    print(f"{key}. {value}")

choice = input("Select an option: ")

if choice.isdigit() and choice in options:
    print(f"You selected: {options[choice]}")

    if choice == "1":
        # Display second set of options
        for key, value in option2.items():
            print(f"{key}. {value}")

        transfer_type = input("Select transfer type: ")

        if transfer_type.isdigit() and transfer_type in option2:
            if transfer_type == "1":
                choice2 = input("Enter mobile number: ")
                # Check if input is all digits
                if not choice2.isdigit():
                    print("Invalid Mobile Number,Please try again.")
                else:
                    if len(choice2)==10:    
                        confirm_number = input("Confirm mobile number: ")
                        if not confirm_number.isdigit():
                            print("Invalid Mobile Number,Please try again.")
                        elif choice2 == confirm_number:
                            amount = input("Enter amount: ")
                            reference = input("Enter reference: ")

                            print(f"You are sending GHC{amount} to {confirm_number}")
                            correct_pin = "1234"
                            pin = input("Enter Momo pin: ")

                            if pin == correct_pin:
                                print("Sent successfully")
                            else:
                                print("Wrong Momo pin")
                        else:
                            print("Numbers do not match")

                    else:
                        print("Invalid mobile number")
            else:
                print(f"You selected transfer type: {option2[transfer_type]}")
        else:
            print("Incorrect choice,try again.")
              
else:
    print(f"Incorrect choice,try again.")


