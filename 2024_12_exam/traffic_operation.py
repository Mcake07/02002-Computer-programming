def traffic_operation(hour):
    if hour < 6 or hour >= 22: return 'night'
    elif (hour >= 7 and hour < 9) or (hour >= 15 and hour < 17): return 'rush hour'
    else: return 'normal'