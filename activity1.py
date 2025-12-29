def check_age():
    while True:
        try:
            age = int(input("Enter your age: "))
            print(f"Your age {age} is a valid integer.")
            if age % 2 == 0:
                print(f"The age {age} is even.")
            else:
                print(f"The age {age} is odd.")
            break
        except ValueError:
            print("Value error: Please enter a valid integer for age.")
check_age()