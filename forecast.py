def forecast_population(base, planned, realization=1.0):
    # base: current population, planned: added by the plan
    if base < 0 or planned < 0:
        raise ValueError("Population values must be non-negative")
    if not 0 <= realization <= 1:
        raise ValueError("Realization must be between 0 and 1")
    return (base + planned) * realization


def households(population, persons_per_household):
    if persons_per_household <= 0:
        raise ValueError("Persons per household must be positive")
    return population / persons_per_household
