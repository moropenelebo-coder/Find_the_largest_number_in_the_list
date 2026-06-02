# Function to find the largest number in a list
def largest_num(numbers):
    """
    This function returns the maximum (largest) number
    from a given list of numbers.
    """
    return max(numbers)  # Built-in Python function to get highest value


# Create a list of numbers from 1 to 50
numbers = list(range(1, 51))

# Print the largest number in the list
print(largest_num(numbers))  # Expected output: 50