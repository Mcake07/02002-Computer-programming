def arrival_times(schedule, delay):
    output = []
    for time in schedule:
        hh, mm = time[0:2], time[3:5]
        hh, mm = int(hh), int(mm)
        mm = (mm + delay) % 60
        hh += (int(time[3:5]) + delay) // 60
        hh %= 24
        output.append(f'{hh:02d}:{mm:02d}')
    return output