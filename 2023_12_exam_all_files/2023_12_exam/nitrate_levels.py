def nitrate_levels(filename):
    with open(filename) as f:
        content = f.read()
    measurements = content.split()
    vlow, low, norm, high, vhigh = 0,0,0,0,0
    for measurement in measurements:
        measurement = float(measurement)
        if measurement <= 4.0: vlow += 1
        elif measurement <= 9.0: low += 1
        elif measurement <= 40.0: norm += 1
        elif measurement < 50.0: high += 1
        elif measurement >= 50.0: vhigh += 1
        else: raise ValueError(f'Measurement {measurement} is invalid')
    return vlow,low,norm,high,vhigh