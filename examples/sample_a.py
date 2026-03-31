"""This module provides documented functions."""

def analyze_string(input_string):
    """Analyze the given string and return its word and character counts.
Parameters
----------
input_string : str
The string to be analyzed.
Returns
-------
tuple of (int, int)
A tuple containing the word count and character count respectively."""
    word_count = count_words(input_string)
    char_count = count_characters(input_string)
    return (word_count, char_count)

def count_words(input_string):
    """Count the number of words in a string.
Parameters
----------
input_string : str
The string to be split into words.
Returns
-------
int
The number of words in the input string."""
    words = input_string.split()
    return len(words)

def count_characters(input_string):
    """Count the number of non‑space characters in a string.
Parameters
----------
input_string : str
The string from which characters are counted; spaces are ignored.
Returns
-------
int
The total number of characters in ``input_string`` after removing spaces."""
    characters_without_spaces = input_string.replace(' ', '').strip()
    return len(characters_without_spaces)

def reverse_list_in_place(input_list):
    """Reverse the list in place.
Parameters
----------
input_list : list
The list to be reversed in place.
Returns
-------
None
This function modifies the list in place and does not return a value."""
    input_list.reverse()
if __name__ == '__main__':
    sample_string = 'Python functions make code organized and reusable'
    sample_list = [101, 62, 66, 45, 99, 18, 266]
    print(f'Original string: "{sample_string}"')
    words, characters = analyze_string(sample_string)
    print(f'Word count: {words}, Character count (without spaces): {characters}')
    print('-' * 20)
    print(f'Original list: {sample_list}')
    reverse_list_in_place(sample_list)
    print(f'Reversed list: {sample_list}')
    print('-' * 20)
    print('Documentation for analyze_string function:')
    help(analyze_string)