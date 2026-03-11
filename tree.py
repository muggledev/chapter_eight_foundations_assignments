# for i in range(1, 6):
#     print("* ", end="")
#     if i%3 == 8:
#         print("* ")
# print()


# for i in range(1, 6):
#     print("* ", end="")
# print ()

height = int(input("Enter how tall you want your tree: "))
print("Here is your tree!")
for i in range(1, height + 1):
    print(f"{'* ' * i:^{height * 2}}")

print(f"{'***':^{height * 2}}\n{'***':^{height * 2}}")


# print(' ' * (height - 2), end = "")

# for i in range(1, 6):
#     print("*", end="")
#     if i % 4 == 2:
#         print(f"*\n{' ' * (height - 2)}", end = "")
# print("")

