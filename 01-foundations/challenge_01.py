'''
Asks the user for an item name (str) and its price (float).

Asks for the quantity (int).

Calculates the total cost and prints a clean receipt line using an f-string (e.g., 3x Coffee = 450.00).

'''


print('hello user what you want to purchage today ...')

item = input('letme know your item name please ::')
price = int(input('MRP of the item is --'))
quantity = int(input('enter how much quantity you want ::'))

def get_amount(item,price,quantity):
    print(f'thanks for the shopping with us :: details are {item} * {price} == {quantity*price}')


get_amount(item,price,quantity)