def reversed_text(text, option):
    output = ''
    words = text.split(' ')
    # for i in range(len(words)):
    #     output += words[i]
    if option == 'letters':
        for i in range(len(words)):
            word = words[i]
            if not i == len(words) -1: output += word[::-1] + ' '
            else: output += word[::-1]
        return output
    elif option == 'words':
        return words[::-1]
    else:
        raise ValueError(f'Input-text "{text}" or option "{option}" is invalid')