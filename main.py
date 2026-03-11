# 8.1 AND 8.2
# This is a for loop. (i is the variable) It tells the computer to copy the line 100 times.
# for i in range(1, 101):
#     print(i)



# for x in <set_of_objects_or_numbers>:
# the above code will look like the code on the line below
# for x in range(1, 11):
#     print(x)
    # run this code until we have visited every object or number in the "set" above'
    # and this code
    # and maybe some more code




# this is a "step" parameter in a "for" loop
# for j in range(1,102, 3):
#     print(j)


# this is a for loop with a phrase
# phrase = "I will not sleep in class."
# for i in range(1, 101):
#     print(phrase)


# exercise 1
# for x in range(1, 11):
#     print(x)

# exercise 2
# for x in range(2, 101, 2):
#     print(x)

# exercise 3 THIS WAS MY ATTEMPT AND IT DIDN'T WORK
# phrase =  "The quick brown fox jumps over the lazy dog"
# for i in str(""):
#     print(i)

# THIS WAS STEPHANIE'S 
# vowels = "aeiou "
# sentence = "the quick brown fox jumped over the lazy dog"
# for i in sentence:
#     if i not in vowels:
#         print(i, end="")


#THIS WAS MICHEL'S EXAMPLE
# sentence = "The quick brown fox jumps over the lazy dog"

# vowels = "aeiou "

# for i in sentence:
#     if i not in vowels:
#         print(i, end="")
# print()


# # exercise 4
# MY ATTEMPT
# math = "2*"
# for i in range(1, 8):
#     print(i)

# LIO'S
# x = int(input('first variable here: '))
# y = int(input('exponent here: '))
# product = x
# for _ in range(1,y):
#     product = product * x
# print(product)

# # OR THIS WAY (WHICH WAS MICHAEL'S WAS)

# x = 2
# y = 7
# product = x
# for _ in range(1,y):
#     product = product * x
# print(product)


# 8.3 WHILE LOOPS****************************************
# Here's the example in the education
# while x < 5:
#    print(x)
#    this will be the outcome: x -= 1

# Here's Michael's example
# count = 0
# while count < 3:
#    count = count +1
#    print("Harry Potter")

# count = 0
# while count < 3:
#    count += 1
#    print("Harry Potter")


# When should you use a while loop? Here's an example.

# for i in range(1, 11):
#    print (i)

# count = 0
# while count < 10:
#    count += 1
#    print(count)


# EXERCISE 1
# x = 1
# while x < 6:
#     print(x)
#     x += 1

# EXERCISE 2
# question = input("What is your favorite kind of cookie?")
# while question != "quit":
#     print(f"{question} cookies are the best")

#     question = input("What is your favorite kind of cookie?")
# print("goodbye")


# STEPHANIE'S EXAMPLE
# while True:  
#     response = input("Do you wanna go??  \n")

#     if response.lower() == 'quit':
#         print("Chill, chill chill. I got no problem with you.")
#         break
#     else:
#         print(f"What do you mean, '{response}'?? Let's take this outside right now!!")




# ASSIGNMENT: PRINT PARTIAL RANGE
# for i in range(1, 11):
#     if i in (2, 3, 4, 5, 6, 7):
#         print (i)

# This is how the class did it:
# for i in range(1, 11):
#   if i in range(2,8):
#       print (i)


# Stephanie's
# for i in range(1, 10):
#     if i > 1 and i < 8:
#         print(i)

# Anastasia's
# x = 1
# while x <= 10:
#     if x >= 2 and x <= 7:
#         print(x)
# x += 1


# PRACTICING WHILE LOOPS
# x = 6
# while x < 20:
#     print(x)
#     x+= 2

# print("End of the line!")






# 8.4 NOTES ***************************

# Using breaks
# i = 0
# while i < 10:
#     i = i + 1
#     if i == 6:
#         break
#     print(i)


# my_list = [1, 2, 3]

# for x in [1, 2, 3,]:
#    for y in ["a", "b", "c"]:
#        print(y, end=" ")
#    print(x, end=" ")
# print("/n/n/n")


# # step 1
# for x in [1,2,3]:
#     print(x)
# # step 2
# for x in ["a", "b", "c"]:
#     print(x)



# for x in range(1, 5):
#     print(f'Loop #{x} starts here')
#     for y in range(10, 20):
#         if y == 15:
#             break
#         print(y)
#     print(f'Loop #{x} ends here')




# for val in [1, 'a', 2, 'b', 3, 'c', 4, 'd', 5]:
#     if type(val) == int:
#         continue
#     print(val)



# for x in range(1, 5):
#     print(f'Loop #{x} starts here')
#     for y in range(10, 20):
#         if y == 15:
#             continue
#         print(y)
#     print(f'Loop #{x} ends here')


# EXERCISE 1
# this one works but doesn't have the break in it
# for x in range (1, 21):
#     for y in range(1, 16):
#         print(y)

# n = 0
# while n < 20:
#     n = n + 1
#     if n == 16:
#         break
#     print(n)


# EXERCISE 2
# for i in ("1111111devpipeline2222222"):
#     if i =='1':
#         continue
#     elif i =='2':
#         break
#     else:
#         print(i, end='')

# print ()
