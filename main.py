words = ['1.hello', '2.bye', '3.triifel', '4.words4']
for word in words:
    word = word.replace('.', '->', 1)
    print(word)