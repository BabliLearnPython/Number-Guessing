import random

while True:
    play = input("\nWould you like to play (y/n): ").lower()
    
    if play == 'n':
        print("Thanks for playing!")
        break
    elif play != 'y':
        print("Please type only 'y' or 'n'!")
        continue

    print("\n1. Easy (1 to 20)\n2. Medium (1 to 100)\n3. Hard (1 to 1000)")

    while True:
        try:
            a = int(input("\nChoose an option from these numbers: "))
            if a in [1,2,3]:
                break
            else:
                print("Choose only number between (1 to 3): ")
        except ValueError:
            print("Type only numbers (1, 2, or 3)!")

    if a == 1:
        max_num = 20
        num = 5
    elif a == 2:
        max_num = 100
        num = 7
    elif a == 3:
        max_num = 1000
        num = 10

    Secret_number = random.randint(1, max_num)
    i = 0
    number = ""
    
    while i < num:
        try:
            user = int(input(f"\nWhat that number can be (1 to {max_num}): "))
        except ValueError:
            print("Type only number.")
            continue

        if user < 1 or user > max_num:
            print(f"Please type a number between 1 and {max_num} only!")
            continue

        i += 1
        left = num - i

        if Secret_number > user:
            print("Number is too low, think higher!")
            print(f"Wrong! {left} attempts left.")
        elif Secret_number < user:
            print("Number is too high, think lower!")
            print(f"Wrong! {left} attempts left.")
        else:
            print("Congratulations! You are the winner in", i, "attempts.")
            break
            
        if number == "":
            number = str(user)
        else:
            number = number + ", " + str(user)
        print("You guessed these numbers:", number)

    else:
        print("The Game is over! The right number was:", Secret_number)
