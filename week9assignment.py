#Variant 3
#Parcel Weight Scanner
def parcel_weight_report(raw_data, threshold_str, delimiter):
    data = " ".join(raw_data.strip().split())
    parts = []
    for part in data.split("|"):
        parts.append(part.strip())
    route_name = parts[0]
    string_readings = parts[1:]
    readings = []
    for i in string_readings:
        readings.append(float(i))
    count = len(readings)
    readings_copy = readings.copy()  # Asl ro'yxatni o'zgartirmaslik sharti (Do not sort the original list)
    readings_copy.sort()
    best = readings_copy[0]
    worst = readings_copy[-1]
    threshold = float(threshold_str)
    heavy_count = 0
    for r in readings:
        if r > threshold:
            heavy_count +=1
    str_weights = []
    for r in readings:
        str_weights.append(str(r))
    joined_weights = delimiter.join(str_weights)
    result_string = (
        f"Route: {route_name}\n"
        f"Count: {count}\n"
        f"Best: {best}\n"
        f"Worst: {worst}\n"
        f"Over {threshold_str}: {heavy_count}\n"
        f"Weights: {joined_weights}"
    )
    return result_string

print(parcel_weight_report(
    "  Route 7  |  2.4  |  5.1  |  3.8  |  6.2  |  1.9  ",
    "5.0", " | "))

print(parcel_weight_report(
    "  Route 12  |  8.3  |  4.5  |  7.1  |  3.9  ",
    "6.0", "-"))