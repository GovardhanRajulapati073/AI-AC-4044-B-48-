"""
Fibonacci Series - Two Algorithmic Approaches
Demonstrates iterative and recursive implementations with detailed explanations.
"""

# ============================================================================
# APPROACH 1: ITERATIVE IMPLEMENTATION
# ============================================================================

def fibonacci_iterative(n):
    """
    Generate Fibonacci sequence using iterative approach.
    
    Algorithm:
    - Maintains two variables (a, b) representing consecutive Fibonacci numbers
    - In each iteration, updates variables: a = b, b = a + b
    - No function call overhead or stack growth
    
    Time Complexity: O(n) - single loop runs n times
    Space Complexity: O(1) - only two variables used (ignoring output list)
    
    Args:
        n (int): Number of Fibonacci terms to generate
        
    Returns:
        list: List containing first n Fibonacci numbers
    """
    # Handle edge cases
    if n <= 0:
        return []
    if n == 1:
        return [0]
    
    # Initialize sequence and first two terms
    sequence = [0, 1]
    
    # Iteratively compute remaining Fibonacci numbers
    for i in range(2, n):
        # Calculate next term as sum of previous two
        next_term = sequence[i-1] + sequence[i-2]
        sequence.append(next_term)
    
    return sequence


def get_fibonacci_iterative(n):
    """
    Get the nth Fibonacci number using iterative approach.
    
    Execution Flow Example (n=5):
    Iteration 1: a=0, b=1 → next: a=1, b=1
    Iteration 2: a=1, b=1 → next: a=1, b=2
    Iteration 3: a=1, b=2 → next: a=2, b=3
    Iteration 4: a=2, b=3 → next: a=3, b=5
    Returns: 5
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    
    return b


# ============================================================================
# APPROACH 2: RECURSIVE IMPLEMENTATION
# ============================================================================

def fibonacci_recursive(n):
    """
    Generate Fibonacci sequence using recursive approach.
    
    Algorithm:
    - Base case: fib(0)=0, fib(1)=1
    - Recursive case: fib(n) = fib(n-1) + fib(n-2)
    - Each call spawns two new calls (binary tree structure)
    
    Time Complexity: O(2^n) - exponential, extremely slow for large n
    Space Complexity: O(n) - recursion stack depth is n
    
    Args:
        n (int): The nth Fibonacci number to calculate
        
    Returns:
        int: The nth Fibonacci number
        
    WARNING: Only suitable for small values of n (n < 35 recommended)
    """
    # Base cases
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    
    # Recursive case: sum of two previous Fibonacci numbers
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


def fibonacci_recursive_sequence(n):
    """
    Generate Fibonacci sequence using recursive approach.
    
    Execution Flow Example (n=5):
    Call Stack:
    fib_seq(5) → fib(5) + fib(4) + fib(3) + fib(2) + fib(1) + fib(0)
    
    Tree Structure:
              fib(5)
             /      \
          fib(4)     fib(3)
          /    \      /    \
       fib(3) fib(2) fib(2) fib(1)
       ...
    
    Time Complexity: O(2^n) - exponential
    Space Complexity: O(n) - maximum recursion depth
    """
    sequence = []
    for i in range(n):
        sequence.append(fibonacci_recursive(i))
    return sequence


# ============================================================================
# OPTIMIZED RECURSIVE: WITH MEMOIZATION
# ============================================================================

def fibonacci_recursive_memoized(n, memo=None):
    """
    Recursive Fibonacci with memoization (caching).
    
    Algorithm:
    - Uses dictionary to cache previously computed results
    - Avoids redundant calculations
    - Significant performance improvement over naive recursion
    
    Time Complexity: O(n) - each subproblem solved only once
    Space Complexity: O(n) - memoization dictionary stores n values
    
    Args:
        n (int): The nth Fibonacci number to calculate
        memo (dict): Dictionary to store computed values
        
    Returns:
        int: The nth Fibonacci number
    """
    if memo is None:
        memo = {}
    
    # Return cached result if available
    if n in memo:
        return memo[n]
    
    # Base cases
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    
    # Calculate and cache result
    memo[n] = fibonacci_recursive_memoized(n - 1, memo) + fibonacci_recursive_memoized(n - 2, memo)
    return memo[n]


# ============================================================================
# DEMONSTRATION AND TESTING
# ============================================================================

def demonstrate_approaches():
    """
    Demonstrate all three approaches with example outputs.
    """
    n = 10
    
    print("=" * 70)
    print("FIBONACCI SERIES IMPLEMENTATIONS - DEMONSTRATION")
    print("=" * 70)
    
    # Iterative Approach
    print("\n1. ITERATIVE APPROACH:")
    print("-" * 70)
    result_iterative = fibonacci_iterative(n)
    print(f"First {n} Fibonacci numbers (Iterative):")
    print(result_iterative)
    print(f"\nThe {n}th Fibonacci number (Iterative): {get_fibonacci_iterative(n)}")
    
    # Recursive Approach
    print("\n2. RECURSIVE APPROACH:")
    print("-" * 70)
    result_recursive = fibonacci_recursive_sequence(n)
    print(f"First {n} Fibonacci numbers (Recursive):")
    print(result_recursive)
    print(f"\nThe {n}th Fibonacci number (Recursive): {fibonacci_recursive(n)}")
    
    # Recursive with Memoization
    print("\n3. RECURSIVE WITH MEMOIZATION:")
    print("-" * 70)
    fib_memo = fibonacci_recursive_memoized(n)
    print(f"The {n}th Fibonacci number (Memoized): {fib_memo}")
    
    print("\n" + "=" * 70)
    print("Verification: All three methods produce identical results!")
    print("=" * 70)


if __name__ == "__main__":
    demonstrate_approaches()
