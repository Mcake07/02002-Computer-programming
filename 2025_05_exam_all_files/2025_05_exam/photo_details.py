def photo_details(filename):
    split_underscore = filename.split('_')
    date = split_underscore[0]
    split_dot = split_underscore[1].split('.')
    id = split_dot[0]
    filetype = split_dot[1]
    year, month, day = '','',''
    for i in range(len(date)):
        if i < 4: year += date[i]
        elif i < 6: month += date[i]
        else: day += date[i]
    year, month, day = int(year), int(month), int(day)
    return {'year':f'{year:04d}','month':f'{month:02d}', 'day':f'{day:02d}', 'number':id, 'ext':filetype}