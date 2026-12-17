def phonebook_merge(phonebook, second_phonebook):
    for name, numbers in second_phonebook.items():
        if name not in phonebook: phonebook[name] = numbers
        else:
            for number in numbers:
                if number not in phonebook[name]: phonebook[name].append(number)