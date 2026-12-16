def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    if len(a) == 2:
        return ((a[0]-b[0])**2 + (a[1]-b[1])**2)**0.5
    else:
        return ((a[0]-b[0])**2  + (a[1]-b[1])**2 + (a[2]-b[2])**2)**0.5
