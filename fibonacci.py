# Program to print Fibonacci sequence up to n terms
# Direct implementation without user-defined functions

print("Fibonacci Sequence Generator")
print("-" * 40)

# Accept user input
n = int(input("Enter the number of terms: "))

# Validate and generate sequence
if n <= 0:
    print("Please enter a positive number.")
else:
    print(f"\nFirst {n} Fibonacci numbers:")
    
    # Initialize first two terms
    a, b = 0, 1
    
    # Generate and print sequence
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b
    
    print("\n" + "-" * 40)
    print("Sequence completed!")
