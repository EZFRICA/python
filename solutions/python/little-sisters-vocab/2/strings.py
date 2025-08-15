def add_prefix_un(word):
    """

    :param word: str of a root word
    :return:  str of root word with un prefix

    This function takes `word` as a parameter and
    returns a new word with an 'un' prefix.
    """

    return "un" + word


def make_word_groups(vocab_words):
    """

    :param vocab_words: list of vocabulary words with a prefix.
    :return: str of prefix followed by vocabulary words with
             prefix applied, separated by ' :: '.

    This function takes a `vocab_words` list and returns a string
    with the prefix  and the words with prefix applied, separated
     by ' :: '.
    """
    if (len(vocab_words) > 3):
        prefix = vocab_words[0]
        words = vocab_words[1:]
        prefix_group = []
        for word in words: 
            new_word = prefix + word
            prefix_group.append(new_word)
    
    return " :: ".join(prefix_group)


def remove_suffix_ness(word):
    """

    :param word: str of word to remove suffix from.
    :return: str of word with suffix removed & spelling adjusted.

    This function takes in a word and returns the base word with `ness` removed.
    """

    word = word.rstrip("ness")
    lettres = list(word)
    voyelles = ['a', 'e', 'i', 'o', 'u', 'y', 'A', 'E', 'I', '0', 'U', 'Y']
    for voyelle in voyelles:
        if ((lettres[-1] == 'i') & (lettres[-2] != voyelle)):
            lettres[-1] = "y"
    word = "".join(lettres)
    return word


def noun_to_verb(sentence, index):
    """

    :param sentence: str that uses the word in sentence
    :param index:  index of the word to remove and transform
    :return:  str word that changes the extracted adjective to a verb.

    A function takes a `sentence` using the
    vocabulary word, and the `index` of the word once that sentence
    is split apart.  The function should return the extracted
    adjective as a verb.
    """

    words = sentence.split()
    return words[index] + 'en'


add_prefix_un("happy")

add_prefix_un("manageable")

make_word_groups(['en', 'close', 'joy', 'lighten'])

make_word_groups(['pre', 'serve', 'dispose', 'position'])

make_word_groups(['auto', 'didactic', 'graph', 'mate'])

remove_suffix_ness("heaviness")

remove_suffix_ness("sadness")

noun_to_verb('I need to make that bright.', -1 )

noun_to_verb('It got dark as the sun set.', 2)