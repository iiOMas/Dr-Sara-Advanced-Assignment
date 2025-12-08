words = ["python", "lambda", "programming", "map", "function"]
char_pairs = list(map(lambda word: (word[0], word[-1]), words))
print(char_pairs)
