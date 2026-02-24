try:
    n=int(input("Enter a number: "))
    while True:
        if n%2!=0:
            break
        print("bye")

        
except ValueError:
    print("Invalid input. Please enter a valid integer.")

