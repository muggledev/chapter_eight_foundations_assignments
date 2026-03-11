import random


chosen_num = random.randint(1,101)


number_of_guesses = 0
while True:
    guess = int(input("Enter a number between 1 and 100:\n"))
    if guess == chosen_num:
        print("You got it!")
        break
    elif guess < chosen_num:
        print("That's too low")
    elif guess > chosen_num:
        print("That's too high")
    else:
        print("")
    number_of_guesses += 1
    print(f"You have guessed {number_of_guesses} times")






# MY ATTEMPT BEFORE TALKING TO SHAR
# for x in range(1, 101):
#     print(words)
# if x == chosen_num:
#     print("You got it!")
# elif x < 59:
#     print("That's too high")
# elif x > 59:
#     print("That's too low")
# else:
#     print("That was fun!", end="")

# HEYDAR'S EXAMPLE:
# import random
# random_num = random.randint(1, 100)
# for _ in range(1, 101):
#     num = int(input("I'm thinking of a number between 1 and 100. Guess the number:"))
#     if random_num == num:
#         print("That's correct!!!")
#         break
#     elif random_num . num:
#         print("Too low!")
#     elif random_num < num:
#         print("Too high")