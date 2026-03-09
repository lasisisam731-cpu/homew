num = int(input("Enter a number: "))
odd_numbers = [x for x in range(num) if x % 2 != 0]

print(odd_numbers)



fruits = ["apple", "banana", "mango", "orange"]
capitalized = [fruit.capitalize() for fruit in fruits]

print(capitalized)