n = int(input("Enter number of rows: "))
choice = input("Enter pattern (up / down / left / right): ").lower()

if choice == "down":
    for i in range(n, 0, -1):
        print(" " * (n - i),end="")
        print("*" * (2 * i - 1))

elif choice == "up":
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * (2 * i - 1))

elif choice == "left":
    
    for i in range(1, n + 1):
        print("*" * i)
    
    for i in range(n-1, 0, -1):
       print("*" * i)

elif choice == "right":
    
    for i in range(1, n + 1):
        print(" " * (n - i),end="")
        print( "*" * i)
    
    for i in range(n - 1, 0, -1):
        print(" " * (n - i),end="")
        print("*" * i)

else:
    print("Invalid input! Please enter up, down, left or right.")


