# Sample Python program in PyCharm

def greet_user(name):
    """Function to greet the user."""
    return f"Hello, {name}! Welcome to PyCharm 🚀"

def add_numbers(a, b):
    """Function to add two numbers."""
    return a + b

if __name__ == "__main__":
    # Greeting
    print(greet_user("Jithender"))

    # Adding numbers
    num1 = 50
    num2 = 50
    result = add_numbers(num1, num2)
    print(f"The sum of {num1} and {num2} is: {result}")
