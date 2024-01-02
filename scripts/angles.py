def mirror(original, base):
    dif = 180 - base
    base = 180
    new = original + dif
    new = new % 360
    dif = base - new

    return original + dif * 2
