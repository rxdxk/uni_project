import random

num = random.randint(1, 100)

for i in range(7):
    try:
        user_num = int(input("Enter a number between 1-100: "))

        if user_num == num:
            print(f"You guessed the number in {i+1} tries!")
            break
        elif user_num < num and 1 < user_num < 100:
            print(f"My number is higher, you have {7-(1+i)} tries left")
        elif user_num > num and 1 < user_num < 100:
            print(f"My number is lower, you have {7-(1+i)} tries left")
        else:
            print(f"enter a valid number, you have {7-(1+i)} tries left")
    except:
        print(f"enter a valid number, you have {7-(1+i)} tries left")
        