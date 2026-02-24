try:
    n=int(input("Enter a number: "))
    d=int(input("Enter a divisor: "))
    result = n / d
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
except ValueError:
    print("Invalid input. Please enter valid integers.")
else:
    print("The result is:", result)
finally:
    print("Execution completed.")    
