def fruit_weights(table):
    standardized = {}
    flagged = {}
    for fruit,amount in table.items(): 
        if not fruit.lower() in flagged:
            flagged[fruit.lower()] = 1
    for fruit,amount in table.items():
        if fruit.lower() in standardized:
            standardized[fruit.lower()] += amount
            flagged[fruit.lower()] += 1
        else:
            standardized[fruit.lower()] = amount
    for fruit, flag in flagged.items():
        if flag != 0:
            standardized[fruit] /= flag
    for fruit, amount in standardized.items():
        standardized[fruit] = int(amount)
    return standardized