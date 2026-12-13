def modified_blackjack(cards):
    for n in range(len(cards)):
        stack = cards[n:]
        for k in range(len(stack)): 
            if sum(stack[:k]) == 21: return n,k
    return -1,-1