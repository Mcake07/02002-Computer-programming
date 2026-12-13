import numpy as np
def two_means(numbers, threshold):
    above, beneath = [],[]
    for i in range(len(numbers)):
        if numbers[i] < threshold: beneath.append(numbers[i])
        elif numbers[i] > threshold: above.append(numbers[i])
    output1, output2 = np.mean(beneath), np.mean(above)
    if len(beneath) == 0: output1 = threshold
    if len(above) == 0: output2 = threshold

    return output1, output2