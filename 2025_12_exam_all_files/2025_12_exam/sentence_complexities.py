def sentence_complexities(filename):
    with open(filename) as f:
        file = f.read()
    sentences = file.split('\n')
    m = []
    for sentence in sentences:
        if sentence == '': break
        word_count = 0
        longest_word_length = 0
        words = sentence.split(' ')
        for i in range(len(words)):
            word_count = i
            if len(words[i]) > longest_word_length: longest_word_length = len(words[i])
        m.append(word_count + longest_word_length)
    return m