# 1. primative datatypes

name = 'harish'     # string
age = 29            # int
height_m = 159      # float
is_learning = True  #bool 



# 2. checking types dynamically 

print(print(name), print(age), print(height_m), print(is_learning))


# 3. f-string :: Modern way to format text
print(f'hi i am {name} and i am {age} years old...')


# 4. User input & type casting (input() always return a string)
daily_hours = input('how many hours you code today ?')
weakly_hours = int(daily_hours) * 7

print(f'probibly i will code around {weakly_hours} hours in a weak')




# mini challange
