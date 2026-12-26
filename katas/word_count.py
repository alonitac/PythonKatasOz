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
    # the pythonic way: return len(sentence.split())
    in_word = False
    counter = 0 
    for c in sentence:
        if not c.isspace() and not in_word:  # a new word
            counter += 1
            in_word = True
        elif c.isspace():
            in_word = False
    return counter




if __name__ == '__main__':
    print(word_count("hello world"))          # 2
    print(word_count("  one   two three "))   # 3
