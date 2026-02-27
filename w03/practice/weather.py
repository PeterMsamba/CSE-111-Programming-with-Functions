def cels_from_fahr(freh):
    """Convert temperature in degrees Fahrenheit to degrees Celsius.

    :param freh: Temperature in degrees Fahrenheit.
    :return: Temperature in degrees Celsius.
    """
    cels = (freh - 32) * 5 / 9
    return cels