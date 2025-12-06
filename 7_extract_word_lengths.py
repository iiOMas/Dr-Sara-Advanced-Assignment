sentences = ["I love programming", "Python is fun"]
word_lengths_list = list(map(lambda sentence: list(map(lambda word: len(word), sentence.split())), sentences))
print(word_lengths_list)
