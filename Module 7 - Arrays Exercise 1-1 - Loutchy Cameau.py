"""Module 7 - Arrays Exercise 1-1
Ask the user for 20 numbers and display them in reverse order.

PSEUDOCODE
START
    Create an empty array NUMBERS
    FOR COUNT = 0 TO 19
        INPUT a number
        Store the number in NUMBERS[COUNT]
    ENDFOR
    FOR COUNT = 19 DOWN TO 0
        DISPLAY NUMBERS[COUNT]
    ENDFOR
STOP
"""

NUMBERS = []

for count in range(20):
    number = float(input(f"Enter number {count + 1} of 20: "))
    NUMBERS.append(number)

print("\nNumbers in reverse order:")
for count in range(19, -1, -1):
    print(NUMBERS[count])
