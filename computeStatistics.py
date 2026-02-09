"""
Compute Statistics Module

This module reads numbers from a file and computes descriptive statistics
using basic algorithms without external libraries.
The statistics computed are: mean, median, mode, standard deviation, variance.
"""

import sys
import time


def read_numbers_from_file(filename):
    """
    Read numbers from a file and return a list of valid numbers.
    Invalid entries are reported as errors but processing continues.

    Args:
        filename: Path to the file containing numbers

    Returns:
        tuple: (list of numbers, list of error messages)
    """
    numbers = []
    errors = []
    line_number = 0

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                line_number += 1
                line = line.strip()

                if not line:
                    continue

                try:
                    # Try to convert to float
                    number = float(line)
                    numbers.append(number)
                except ValueError:
                    error_msg = (f"Error at line {line_number}: "
                                f"'{line}' is not a valid number")
                    errors.append(error_msg)
                    print(error_msg)

    except FileNotFoundError:
        error_msg = f"Error: File '{filename}' not found."
        errors.append(error_msg)
        print(error_msg)
    except IOError as e:
        error_msg = f"Error reading file: {e}"
        errors.append(error_msg)
        print(error_msg)

    return numbers, errors


def calculate_mean(numbers):
    """
    Calculate the mean (average) of numbers.

    Args:
        numbers: List of numbers

    Returns:
        float: Mean value
    """
    if not numbers:
        return 0

    total = 0
    for num in numbers:
        total += num

    return total / len(numbers)


def calculate_median(numbers):
    """
    Calculate the median of numbers.

    Args:
        numbers: List of numbers

    Returns:
        float: Median value
    """
    if not numbers:
        return 0

    # Sort numbers using bubble sort
    sorted_numbers = list(numbers)
    n = len(sorted_numbers)

    for i in range(n):
        for j in range(0, n - i - 1):
            if sorted_numbers[j] > sorted_numbers[j + 1]:
                sorted_numbers[j], sorted_numbers[j + 1] = (
                    sorted_numbers[j + 1], sorted_numbers[j]
                )

    if n % 2 == 1:
        return sorted_numbers[n // 2]

    middle1 = sorted_numbers[n // 2 - 1]
    middle2 = sorted_numbers[n // 2]
    return (middle1 + middle2) / 2


def calculate_mode(numbers):
    """
    Calculate the mode (most frequent value) of numbers.

    Args:
        numbers: List of numbers

    Returns:
        float: Mode value or None if no mode exists
    """
    if not numbers:
        return None

    max_count = 0
    mode_value = None

    for num in numbers:
        count = 0
        for other_num in numbers:
            if num == other_num:
                count += 1

        if count > max_count:
            max_count = count
            mode_value = num

    # If all numbers appear only once, there's no mode
    if max_count == 1:
        return None

    return mode_value


def calculate_variance(numbers, mean):
    """
    Calculate the variance of numbers.

    Args:
        numbers: List of numbers
        mean: The mean value

    Returns:
        float: Variance value
    """
    if not numbers or len(numbers) == 0:
        return 0

    sum_squared_diff = 0
    for num in numbers:
        diff = num - mean
        sum_squared_diff += diff * diff

    variance = sum_squared_diff / len(numbers)
    return variance


def calculate_standard_deviation(variance):
    """
    Calculate the standard deviation from variance.

    Args:
        variance: The variance value

    Returns:
        float: Standard deviation value
    """
    if variance < 0:
        return 0

    # Calculate square root using Newton's method
    if variance == 0:
        return 0

    sqrt_value = variance
    for _ in range(100):
        sqrt_value = (sqrt_value + variance / sqrt_value) / 2

    return sqrt_value


def write_results_to_file(results, filename="StatisticsResults.txt"):
    """
    Write statistics results to a file.

    Args:
        results: Dictionary containing statistics results
        filename: Output filename
    """
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write("=" * 50 + "\n")
            file.write("DESCRIPTIVE STATISTICS RESULTS\n")
            file.write("=" * 50 + "\n\n")

            file.write(f"Count of numbers: {results['count']}\n")
            file.write(f"Mean: {results['mean']:.6f}\n")
            file.write(f"Median: {results['median']:.6f}\n")

            if results['mode'] is not None:
                file.write(f"Mode: {results['mode']:.6f}\n")
            else:
                file.write("Mode: No mode found\n")

            file.write(f"Variance: {results['variance']:.6f}\n")
            file.write(f"Standard Deviation: {results['std_dev']:.6f}\n")
            file.write(f"\nExecution Time: {results['exec_time']:.4f} seconds\n")
            file.write("=" * 50 + "\n")

        print(f"\nResults written to {filename}")

    except IOError as e:
        print(f"Error writing to file: {e}")


def main():
    """
    Main function to orchestrate the statistics computation.
    """
    if len(sys.argv) != 2:
        print("Usage: python computeStatistics.py <filename>")
        sys.exit(1)

    start_time = time.time()

    filename = sys.argv[1]
    numbers, errors = read_numbers_from_file(filename)

    if not numbers:
        print("\nNo valid numbers found in the file.")
        sys.exit(1)

    mean = calculate_mean(numbers)
    median = calculate_median(numbers)
    mode = calculate_mode(numbers)
    variance = calculate_variance(numbers, mean)
    std_dev = calculate_standard_deviation(variance)

    exec_time = time.time() - start_time

    results = {
        'count': len(numbers),
        'mean': mean,
        'median': median,
        'mode': mode,
        'variance': variance,
        'std_dev': std_dev,
        'exec_time': exec_time
    }

    # Print results to console
    print("\n" + "=" * 50)
    print("DESCRIPTIVE STATISTICS RESULTS")
    print("=" * 50)
    print(f"Count of numbers: {results['count']}")
    print(f"Mean: {results['mean']:.6f}")
    print(f"Median: {results['median']:.6f}")

    if results['mode'] is not None:
        print(f"Mode: {results['mode']:.6f}")
    else:
        print("Mode: No mode found")

    print(f"Variance: {results['variance']:.6f}")
    print(f"Standard Deviation: {results['std_dev']:.6f}")
    print(f"\nExecution Time: {results['exec_time']:.4f} seconds")
    print("=" * 50)

    # Write results to file
    write_results_to_file(results)


if __name__ == "__main__":
    main()
