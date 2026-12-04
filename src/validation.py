def calculate_total(quantity, unit_price, tax):
    return (quantity * unit_price) + tax


def validate_total(quantity, unit_price, tax, actual_total):
    expected_total = calculate_total(
        quantity,
        unit_price,
        tax
    )

    difference = abs(expected_total - actual_total)

    if difference > 1:
        return "Needs Review"

    return "Valid"