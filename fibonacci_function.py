"""
Fibonacci Sequence Generator - Function-Based Implementation
This module demonstrates modular design with separate functions
for generating Fibonacci sequences and handling user interaction.
"""

def generate_fibonacci(n):
    """
    Generate Fibonacci sequence up to n terms.
    
    Args:
        n (int): Number of Fibonacci terms to generate
        
    Returns:
        list: List containing the Fibonacci sequence
        
    Raises:
        ValueError: If n is not a positive integer
    """
    # Validate input
    if not isinstance(n, int) or n <= 0:
        raise ValueError("Number of terms must be a positive integer.")
    
    # Initialize the Fibonacci sequence with first term
    fibonacci_sequence = []
    
    # Initialize first two terms
    a, b = 0, 1
    
    # Generate Fibonacci numbers up to n terms
    for _ in range(n):
        fibonacci_sequence.append(a)
        a, b = b, a + b
    
    return fibonacci_sequence


def display_sequence(sequence):
    """
    Display the Fibonacci sequence in a formatted manner.
    
    Args:
        sequence (list): List of Fibonacci numbers to display
    """
    print(f"\nFirst {len(sequence)} Fibonacci numbers:")
    print(" ".join(map(str, sequence)))


def get_user_input():
    """
    Prompt user for input and return the number of terms.
    
    Returns:
        int: Number of Fibonacci terms requested by user
    """
    while True:
        try:
            n = int(input("Enter the number of terms: "))
            if n <= 0:
                print("Please enter a positive number.")
                continue
            return n
        except ValueError:
            print("Invalid input. Please enter a valid integer.")


def main():
    """
    Main function to orchestrate the Fibonacci sequence generation.
    Handles user interaction and displays results.
    """
    print("Fibonacci Sequence Generator")
    print("-" * 40)
    
    try:
        # Get number of terms from user
        n = get_user_input()
        
        # Generate Fibonacci sequence
        sequence = generate_fibonacci(n)
        
        # Display the sequence
        display_sequence(sequence)
        
        print("-" * 40)
        print("Sequence completed!")
        
    except ValueError as e:
        print(f"Error: {e}")


# Entry point of the program
if __name__ == "__main__":
    main()
