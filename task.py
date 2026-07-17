import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

let = 0
sym = 0
num = 0
a = ""
b = ""
c = ""

for i in letters:
    if let < nr_letters:
        x = letters[random.randint(0,25)]
        let += 1
        a += x

for j in numbers:
    if num < nr_numbers:
        y = numbers[random.randint(0,9)]
        num += 1
        b += y

for k in symbols:
    if sym < nr_symbols:
        z = symbols[random.randint(0,8)]
        sym += 1
        c += z

order_password = a + b + c
total_index_password = len(order_password) - 1

jumble = list(order_password)
random.shuffle(jumble)

password = "".join(jumble)
print(password)