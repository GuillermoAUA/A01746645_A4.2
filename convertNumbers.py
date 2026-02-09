"""
Convert Numbers Module

This module reads numbers from a file and converts them to binary
and hexadecimal representations using basic algorithms.
"""

import sys
import time


def read_numbers_from_file(filename):
    """
    Read numbers from a file and return a list of valid integers.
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
                    # Convert to integer
                    number = int(float(line))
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


def decimal_to_binary(number):
    """
    Convert a decimal number to binary using basic algorithm.

    Args:
        number: Positive integer to convert

    Returns:
        str: Binary representation
    """
    if number == 0:
        return "0"

    # Handle negative numbers
    is_negative = number < 0
    number = abs(number)

    binary = ""
    while number > 0:
        remainder = number % 2
        binary = str(remainder) + binary
        number = number // 2

    if is_negative:
        binary = "-" + binary

    return binary


def decimal_to_hexadecimal(number):
    """
    Convert a decimal number to hexadecimal using basic algorithm.

    Args:
        number: Positive integer to convert

    Returns:
        str: Hexadecimal representation (lowercase)
    """
    hex_chars = "0123456789abcdef"

    if number == 0:
        return "0"

    # Handle negative numbers
    is_negative = number < 0
    number = abs(number)

    hexadecimal = ""
    while number > 0:
        remainder = number % 16
        hexadecimal = hex_chars[remainder] + hexadecimal
        number = number // 16

    if is_negative:
        hexadecimal = "-" + hexadecimal

    return hexadecimal


def write_results_to_file(results, filename="ConvertionResults.txt"):
    """
    Write conversion results to a file.

    Args:
        results: Dictionary containing conversion results
        filename: Output filename
    """
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write("=" * 60 + "\n")
            file.write("NUMBER CONVERSION RESULTS\n")
            file.write("=" * 60 + "\n\n")

            file.write("Decimal | Binary | Hexadecimal\n")
            file.write("-" * 60 + "\n")

            for conversion in results['conversions']:
                decimal = conversion['decimal']
                binary = conversion['binary']
                hexadecimal = conversion['hexadecimal']
                file.write(f"{decimal:>7} | {binary:>20} | {hexadecimal:>15}\n")

            file.write("\n" + "=" * 60 + "\n")
            file.write(f"Total numbers converted: {results['count']}\n")
            file.write(f"Execution Time: {results['exec_time']:.4f} seconds\n")
            file.write("=" * 60 + "\n")

        print(f"\nResults written to {filename}")

    except IOError as e:
        print(f"Error writing to file: {e}")


def main():
    """
    Main function to orchestrate the number conversion.
    """
    if len(sys.argv) != 2:
        print("Usage: python convertNumbers.py <filename>")
        sys.exit(1)

    start_time = time.time()

    filename = sys.argv[1]
    numbers, errors = read_numbers_from_file(filename)

    if not numbers:
        print("\nNo valid numbers found in the file.")
        sys.exit(1)

    conversions = []

    for number in numbers:
        binary = decimal_to_binary(number)
        hexadecimal = decimal_to_hexadecimal(number)

        conversions.append({
            'decimal': number,
            'binary': binary,
            'hexadecimal': hexadecimal
        })

    exec_time = time.time() - start_time

    results = {
        'conversions': conversions,
        'count': len(numbers),
        'exec_time': exec_time
    }

    # Print results to console
    print("\n" + "=" * 60)
    print("NUMBER CONVERSION RESULTS")
    print("=" * 60)
    print("Decimal | Binary | Hexadecimal")
    print("-" * 60)

    for conversion in conversions:
        decimal = conversion['decimal']
        binary = conversion['binary']
        hexadecimal = conversion['hexadecimal']
        print(f"{decimal:>7} | {binary:>20} | {hexadecimal:>15}")

    print("\n" + "=" * 60)
    print(f"Total numbers converted: {results['count']}")
    print(f"Execution Time: {results['exec_time']:.4f} seconds")
    print("=" * 60)

    # Write results to file
    write_results_to_file(results)


if __name__ == "__main__":
    main()
