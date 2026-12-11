def bubble_sort(numbers):
    """Sort a list of numbers in ascending order using bubble sort.

    Args:
        numbers (list): The list of numbers to sort.

    Returns:
        list: The sorted list of numbers.
    """
    
    # bubble_sort has been refactored
    for i in range(len(numbers) - 1):
        swapped = False

        for j in range(len(numbers) - i - 1):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
                swapped = True

        if not swapped:
            break

    return numbers


def sum_of_squares(numbers):
    """Return the sum of the squares of the provided numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number squared.
    """

    
    # sum_of_squares has been simplified
    return sum(n * n for n in numbers)
