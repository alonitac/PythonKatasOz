"""Count the words in a sentence."""


def word_count(sentence):
    """
    Counts how many words are in a sentence.

    Words are separated by whitespace. Repeated spaces, tabs, and newlines
    count as a single break. 

    Args:
        sentence: the text to count

    Returns:
        the number of words. An empty or whitespace-only sentence returns 0.
    """

    count = 0 
    in_word = False

    for char in sentence:
        if char.isspace():
            in_word = False
        elif not in_word:
            count += 1
            in_word = True

    return count

if __name__ == '__main__':
    print(word_count("hello world"))          # 2
    print(word_count("  one   two three "))   # 3
