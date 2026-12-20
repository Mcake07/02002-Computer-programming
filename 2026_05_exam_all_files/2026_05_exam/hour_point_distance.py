import math

def hour_point_distance(h1, h2):
    return 2 * math.sin((abs(h1 - h2) * (2 * math.pi / 12))/(2))