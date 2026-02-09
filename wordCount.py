"""
Word Count Module

This module reads words from a file and counts the frequency of each
distinct word using basic algorithms.
"""

import sys
import time


def read_words_from_file(filename):
    """
    Read words from a file and return a list of words.
    Invalid entries are reported as errors but processing continues.

    Args:
        filename: Path to the file containing words

    Returns:
        tuple: (list of words, list of error messages)
    """
    words = []
    errors = []

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()

            # Split by whitespace and process
            raw_words = content.split()

            for word in raw_words:
                # Clean word of punctuation and convert to lowercase
                cleaned_word = ""
                for char in word:
                    if char.isalnum() or char == '-' or char == "'":
                        cleaned_word += char.lower()

                if cleaned_word:
                    words.append(cleaned_word)

    except FileNotFoundError:
        error_msg = f"Error: File '{filename}' not found."
        errors.append(error_msg)
        print(error_msg)
    except IOError as e:
        error_msg = f"Error reading file: {e}"
        errors.append(error_msg)
        print(error_msg)

    return words, errors


def count_word_frequency(words):
    """
    Count the frequency of each distinct word.

    Args:
        words: List of words

    Returns:
        list: List of tuples (word, count) sorted by count descending
    """
    word_counts = []

    # Count frequencies
    for word in words:
        found = False
        for i, (w, count) in enumerate(word_counts):
            if w == word:
                word_counts[i] = (w, count + 1)
                found = True
                break

        if not found:
            word_counts.append((word, 1))

    # Sort by count (descending) using bubble sort
    n = len(word_counts)
    for i in range(n):
        for j in range(0, n - i - 1):
            if word_counts[j][1] < word_counts[j + 1][1]:
                word_counts[j], word_counts[j + 1] = (
                    word_counts[j + 1], word_counts[j]
                )

    return word_counts


def write_results_to_file(results, filename="WordCountResults.txt"):
    """
    Write word count results to a file.

    Args:
        results: Dictionary containing word count results
        filename: Output filename
    """
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write("=" * 60 + "\n")
            file.write("WORD COUNT RESULTS\n")
            file.write("=" * 60 + "\n\n")

            file.write("Word | Count\n")
            file.write("-" * 60 + "\n")

            for word, count in results['word_counts']:
                file.write(f"{word:<40} | {count:>10}\n")

            file.write("\n" + "=" * 60 + "\n")
            file.write(f"Total distinct words: {results['distinct_count']}\n")
            file.write(f"Total words: {results['total_count']}\n")
            file.write(f"Execution Time: {results['exec_time']:.4f} seconds\n")
            file.write("=" * 60 + "\n")

        print(f"\nResults written to {filename}")

    except IOError as e:
        print(f"Error writing to file: {e}")


def main():
    """
    Main function to orchestrate word counting.
    """
    if len(sys.argv) != 2:
        print("Usage: python wordCount.py <filename>")
        sys.exit(1)

    start_time = time.time()

    filename = sys.argv[1]
    words, errors = read_words_from_file(filename)

    if not words:
        print("\nNo words found in the file.")
        sys.exit(1)

    word_counts = count_word_frequency(words)

    exec_time = time.time() - start_time

    results = {
        'word_counts': word_counts,
        'distinct_count': len(word_counts),
        'total_count': len(words),
        'exec_time': exec_time
    }

    # Print results to console
    print("\n" + "=" * 60)
    print("WORD COUNT RESULTS")
    print("=" * 60)
    print("Word | Count")
    print("-" * 60)

    for word, count in word_counts:
        print(f"{word:<40} | {count:>10}")

    print("\n" + "=" * 60)
    print(f"Total distinct words: {results['distinct_count']}")
    print(f"Total words: {results['total_count']}")
    print(f"Execution Time: {results['exec_time']:.4f} seconds")
    print("=" * 60)

    # Write results to file
    write_results_to_file(results)


if __name__ == "__main__":
    main()
