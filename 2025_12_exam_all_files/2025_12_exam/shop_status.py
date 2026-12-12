def shop_status(day, hour):
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    if day not in days: raise ValueError(f'{day} er ikke en valid dag')
    if day == days[-2] or day == days[-1]: return False, days[0], 9
    elif (hour < 9) or (hour >= 17): return False, days[days.index(day) + 1], 9
    else: return True, day, 17