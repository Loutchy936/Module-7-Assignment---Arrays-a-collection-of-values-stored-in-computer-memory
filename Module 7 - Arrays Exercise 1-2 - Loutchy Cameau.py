"""Module 7 - Arrays Exercise 1-2
Accept up to 20 numbers. Stop when the sentinel -1 is entered.
Display the entered numbers in reverse order.

PSEUDOCODE
START
    Create an empty array NUMBERS
    SET SENTINEL = -1
    WHILE array size is less than 20
        INPUT a number
        IF number equals SENTINEL
            EXIT loop
        ELSE
            Add number to NUMBERS
        ENDIF
    ENDWHILE
    FOR COUNT = array size - 1 DOWN TO 0
        DISPLAY NUMBERS[COUNT]
    ENDFOR
STOP
"""

NUMBERS = []
SENTINEL = -1
MAX_NUMBERS = 20

while len(NUMBERS) < MAX_NUMBERS:
    number = float(input("Enter a number (-1 to stop): "))
    if number == SENTINEL:
        break
    NUMBERS.append(number)

print("\nNumbers in reverse order:")
for count in range(len(NUMBERS) - 1, -1, -1):
    print(NUMBERS[count])
