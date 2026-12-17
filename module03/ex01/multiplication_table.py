#!/usr/bin/env python3
number = int(input("Enter a number\n"))
print("Invalid input: please enter a valid number.")

i = 0
while i <= 9:
        print(str(i) + " x " + str(number) + " = " + str(i * number))
        i += 1

