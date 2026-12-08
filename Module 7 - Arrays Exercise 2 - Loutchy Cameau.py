"""Module 7 - Arrays Exercise 2: Jumpin' Jive Coffee Shop
Coffee costs $2.00. The user enters add-ins until typing "done".
After each entry, display its price or the required unavailable message.
Then display the order total.

PSEUDOCODE
START
    SET COFFEE_PRICE = 2.00
    Create array ADD_IN_NAMES with the four add-in names
    Create array ADD_IN_PRICES with matching prices
    SET TOTAL = COFFEE_PRICE
    WHILE true
        INPUT an add-in or "done"
        IF entry equals "done"
            EXIT loop
        ELSE IF entry is in ADD_IN_NAMES
            FIND its position in ADD_IN_NAMES
            GET price from ADD_IN_PRICES at the same position
            DISPLAY price
            ADD price to TOTAL
        ELSE
            DISPLAY "Sorry, we do not carry that"
        ENDIF
    ENDWHILE
    DISPLAY TOTAL
STOP
"""

ADD_IN_NAMES = [
    "whipped cream",
    "cinnamon",
    "chocolate sauce",
    "amaretto"
]
ADD_IN_PRICES = [0.89, 0.25, 0.59, 1.50]
COFFEE_PRICE = 2.00

total = COFFEE_PRICE

print("Welcome to Jumpin' Jive Coffee Shop!")
print(f"Coffee price: ${COFFEE_PRICE:.2f}")
print("Available add-ins: whipped cream, cinnamon, chocolate sauce, amaretto")
print('Type "done" when you finish.')

while True:
    item = input("Enter an add-in: ").strip().lower()
    if item == "done":
        break
    if item in ADD_IN_NAMES:
        position = ADD_IN_NAMES.index(item)
        price = ADD_IN_PRICES[position]
        print(f"{item.title()}: ${price:.2f}")
        total += price
    else:
        print("Sorry, we do not carry that")

print(f"Total price for your order: ${total:.2f}")
