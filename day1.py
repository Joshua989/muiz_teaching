'''#python basics variable, Data type, operation
name = 'joshau'
is_student = True
_account_balance = 1000.50
accountBalnece = 1000.50

age = 30
print(type(age))

price = 99.99
print(type(price))


name = 'Joshua'
sentence = "My name is " + name + " and I am " + str(age) + " years old."
print(sentence)
multiple_line = """
hsksk dkdldd ksls ssksks sslsls sss sskskss s s
snssls slsls sslsls slssls skss smsslss slsms s,ss sksks dsmsksbs fmfd
dkdkd slsld dldkdn dm dlsls s

"""
print(multiple_line)


is_active = True
is_admin = False




x = 5
y = float(x)
print(type(y))

a = 9.8
b = int(a)
print(type(b))

num = 100
text = str(num)
print(type(text))


pi = 3.14159
GRAVITY = 9.81
'''
a = 10
b = 20
print(a + b)  # Addition
print(a - b)  # Subtraction
print(a * b)  # Multiplication
print(a / b)  # Division
print(a % b)  # Modulus
print(a ** b)  # Exponentiation

x, y = 5, 7

print(x == y)
print(x != y)
print(x > y)
print(x < y)
print(x >= y)
print(x <= y)


is_student = True
is_employed = True

print(is_student and is_employed)  # Logical AND
print(is_student or is_employed)   # Logical OR
print(not is_student)             # Logical NOT



first_name = "John"
last_name = "Doe"
age = 25


print("my name is " + first_name + " " + last_name )
print(f"My name is {first_name} {last_name} and i am {age} years old. ")  # f-string formatting



text = "  hello world  "

print(text.upper())
print(text.lower())
print(text.strip())
print(text.replace("world", "Python"))
print(text.split())  # Split by space


word = "python"
print(word[0])  # First character
print(word[-1])  # Last character
print(word[0:4])  # Slice from index 1 to 3
