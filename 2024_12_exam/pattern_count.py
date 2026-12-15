def pattern_count(filename, pattern):
    with open(filename) as f:
        content = f.read().replace('\n','')
    return content.count(pattern)