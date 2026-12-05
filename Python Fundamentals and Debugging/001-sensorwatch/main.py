from sensor import calculate_average, get_status, get_max_temperature


def main():
    readings = [21, 25, 30]

    average = calculate_average(readings)
    latest = readings[-1]
    status = get_status(latest)
    max_temp = get_max_temperature(readings)
    print(f"Average temperature: {average:.2f} C")
    print(f"Latest temperature: {latest} C")
    print(f"Equipment status: {status}")
    print(f"Max Temperature: {max_temp} C")


if __name__ == "__main__":
    main()
