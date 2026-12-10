# Part A: if / elif / else (Decision Making)


# 1. if / elif / else

expence = float(input('Enter Expence amout ::'))
if expence <= 0:
    print(f'Invalid amount, Must be greather than Zero.')
elif expence < 500:
    print(f'small expence - not eligible')
elif expence < 2000:
    print(f'medium expences - you may use credit card ..')

else:
    print(f'large Expences - will call for credit card ..')




# 2. for loop with range()
language = 'python'
for each in language:
    print(f'current letter is {each}')



# 3. while loop
total = 0.0
while True:
    amount = float(input('enter amount value ::'))

    if amount == 0:
        break
    if amount < 0:
        print(f'negative value{amount}')
        continue
    total += amount

print(f"Final Total: {total:.2f}")





#  adding line to get confilts -- # qB
