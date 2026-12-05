def calculate_average(readings):
    if len(readings) == 0:
        return 0.0

    total = sum(readings)
    average = total / len(readings)

    return average


def get_status(temperature):
    if temperature < 20:
        return "COLD"
    elif temperature >= 30:
        return "ALERT"
    else:
        return "NORMAL"


def get_max_temperature(readings):
    if not readings:
        return None
    max_temp = readings[0]
    for reading in readings:
        if reading > max_temp:
            max_temp = reading
    return max_temp