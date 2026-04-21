def calculate_freshness(gas, temp, humidity):
    freshness = 100 - (0.05 * gas + 0.8 * temp + 0.3 * humidity)
    return max(0, min(100, freshness))

def get_status(freshness):
    if freshness > 80:
        return "Fresh"
    elif freshness > 50:
        return "Moderate"
    else:
        return "Spoiled"