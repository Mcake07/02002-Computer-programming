from standardize_address import standardize_address

returned = standardize_address("Kongens_Lyngby_2800")
expected = "2800 Kongens Lyngby"

if returned != expected:
    print('Test for Standardize Address failed because returned was:')
    print(repr(returned))
    print('instead of:')
    print(repr(expected))
else:
    print('Test for Standardize Address passed')