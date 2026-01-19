# datatypes_demo.py
# Demonstration of variables, data types, type conversion, and dynamic typing

# Declaring variables of different data types
integer_var = 10              # int
float_var = 25.5              # float
string_var = "Python"         # string
boolean_var = True            # boolean

# Printing values and their types
print("Integer Value:", integer_var, "| Type:", type(integer_var))
print("Float Value:", float_var, "| Type:", type(float_var))
print("String Value:", string_var, "| Type:", type(string_var))
print("Boolean Value:", boolean_var, "| Type:", type(boolean_var))

print("\n--- Arithmetic Operations ---")
# Arithmetic operations
addition = integer_var + float_var
multiplication = integer_var * 2

print("Addition:", addition)
print("Multiplication:", multiplication)

print("\n--- Type Conversion ---")
# Taking user input (input is always string)
user_age = input("Enter your age: ")

try:
    # Converting string input to integer
    age_int = int(user_age)
    age_float = float(user_age)

    print("Age as Integer:", age_int, "| Type:", type(age_int))
    print("Age as Float:", age_float, "| Type:", type(age_float))

except ValueError:
    print("Invalid input! Please enter numeric value.")

print("\n--- String Concatenation ---")
# Proper concatenation
print("My age is " + str(integer_var))

print("\n--- Dynamic Typing Demo ---")
# Dynamic typing example
dynamic_var = 100
print("Value:", dynamic_var, "| Type:", type(dynamic_var))

dynamic_var = "Now I am a string"
print("Value:", dynamic_var, "| Type:", type(dynamic_var))
