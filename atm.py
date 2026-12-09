
pin = "2007"
attempts = 0

while attempts < 2:
    user_pin = input("enter the atm pin: ")

    if user_pin == pin:
        print("login sucessful")
        break
    else:
        attempts += 1
        print("worng pin")

if attempts == 2:
    print("account locked")
