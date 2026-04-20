'''num = int(input("Enter a number between 1 and 100: "))

# Use for loop to validate the number
for i in range(1, 101):
    if num == i:
        print("Valid number:", num)
        break
else:
    print("Invalid input! Number not in range 1 to 100.")


#Print numbers from 1 to 20, skipping multiples of 3
for i in range(1, 21):
    if i % 3 == 0:
        continue   
    print(i)


# Loop from 1 to 50
for i in range(1, 51):
    if i % 9 == 0:
        print("Stopping at:", i)
        break  
    print(i)

num = int(input("Enter a number: "))

# Countdown using while loop
while num >= 1:
    print(num)
    num -= 1


num = int(input("Enter a number: "))

# Countdown using while loop
while num >= 1:
    if num == 5:
        pass   
    else:
        print(num)
    num -= 1


num = int(input("Enter a number: "))

# Loop until number is less than 1
while True:
    if num < 1:
        break   
    if num == 5:
        pass    
    else:
        print(num)

    num -= 1


word = "PYTHON"

for letter in word:
    if letter == "H":
        continue   
    print(letter)

num = 20

while num >= 1:
    print(num)
    num -= 1

num = 20

while num >= 1:
    if num == 17:
        num -= 1
        continue

    print(num)
    num -= 1'''


num = 20

while num >= 1:
    if num == 17:
        num -= 1
        continue   

    if num == 13:
        break      

    print(num)
    num -= 1
