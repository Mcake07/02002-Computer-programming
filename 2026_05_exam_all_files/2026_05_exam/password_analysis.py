def password_analysis(password):
    letters,digits = 'qwertyuioplkjhgfdsazxcvbnm','0123456789'
    count_let, count_dig = 0,0
    for char in password:
        char = char.lower()
        if char in letters: count_let += 1
        if char in digits: count_dig += 1
    return count_let, count_dig