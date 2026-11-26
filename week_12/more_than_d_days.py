import numpy as np

months = np.array(['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])
days = np.array([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31])

d = 30

boolean_mask = days > d
print(boolean_mask)
months_with_more_than_d_days = months[boolean_mask]

print(months_with_more_than_d_days)