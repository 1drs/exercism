"""Functions to prevent a nuclear meltdown."""


def is_criticality_balanced(temperature, neutrons_emitted):

    if type(temperature) != int and type(temperature) != float:
        raise ValueError("temperature must be int or float")
    if type(neutrons_emitted) != int and type(neutrons_emitted) != float:
        raise ValueError("neutrons_emitted must be int or float")

    criticality_balanced = (
        (temperature < 800)
        and (neutrons_emitted > 500)
        and (temperature * neutrons_emitted < 500000)
    )
    return criticality_balanced


def reactor_efficiency(voltage, current, theoretical_max_power):

    generated_power = voltage * current
    value = (generated_power / theoretical_max_power) * 100
    if value >= 80:
        power_output = "green"
    elif value < 80 and value >= 60:
        power_output = "orange"
    elif value < 60 and value >= 30:
        power_output = "red"
    else:
        power_output = "black"
    return power_output


def fail_safe(temperature, neutrons_produced_per_second, threshold):

    daya = temperature * neutrons_produced_per_second

    if daya < (0.9 * threshold):
        result = "LOW"
    elif daya >= (0.9 * threshold) and daya <= (1.1 * threshold):
        result = "NORMAL"
    else:
        result = "DANGER"
    return result
