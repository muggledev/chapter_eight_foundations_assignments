# while True:
#     question = int(input("Which years were leap years? Press Enter to add your guess:"))
#     year = int(input("Enter a year after 1752 AD:"))
#     if year%4 == 0:
#         print




# THIS IS MY MAIN ATTEMPT
# question = int(input("Which years were leap years after 1752 AD? Enter your guess:\n"))
# for y in range(1752,9999):
#     if question%4 == 0 and (question%100 != 0 or question%400 == 0):
#         print("Correct! That was a leap year.")
#         break
#     else:
#         print(f'{int(input("Eh! Wrong! Guess again:\n"))}')



# THIS IS MY WHILE LOOP SUBMISSION
question = int(input("Which years were leap years after 1752 AD? Enter your guess:\n"))
while True:
    if question%4 == 0 and (question%100 != 0 or question%400 == 0):
        print("True")
        break
    else:
        print("False")
        break
      







# while True:
#     question = int(input("Which years were leap years after 1752 AD? Enter your guess:\n"))
#     if question%4 == 0:
#         print("Correct! That was a leap year.")
#         break
#     elif question%100 != 0:
#         print("Nope! Try again!")
#         break
#     if not question%400 == 0:
#         print("You got it! That was a leap year.")
#     else:
#         print("Eh! Wrong! Guess again:")
#         break