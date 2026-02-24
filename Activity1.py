try:
    n=int(input("Enter a number: "))
    print("The number is: ",n )
except ValueError:
    print("Invalid input. Please enter a valid integer.")