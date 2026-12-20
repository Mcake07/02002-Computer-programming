from buying_options import buying_options

prices = {'mango': 4.5, 'banana': 3.5, 'chocolate': 10.0}
returned = buying_options(prices, 15.0)
expected = {'mango': 3, 'banana': 4, 'chocolate': 1}

if returned != expected:
    print('Test for task 6 failed because returned was:')
    print(repr(returned))
    print('instead of:')
    print(repr(expected))
else:
    print('Test for task 6 passed')
