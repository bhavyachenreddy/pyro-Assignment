def decode_tbcd(hex_string):

    hex_string = hex_string.replace(" ", "").upper()

    result = ""

    for i in range(0, len(hex_string), 2):

        byte = hex_string[i:i+2]

        low = byte[1]
        high = byte[0]

        result += low

        if high != "F":
            result += high

    return result


def encode_tbcd(number):

    number = str(number)

    if not number.isdigit():
        raise ValueError("Input must contain only digits")

    if len(number) % 2 != 0:
        number += "F"

    result = []

    for i in range(0, len(number), 2):

        pair = number[i:i+2]

        result.append(pair[1] + pair[0])

    return " ".join(result)


# Testing
decoded = decode_tbcd("00 01 01 21 43 65 87 F9")

print("Decoded IMSI:", decoded)

encoded = encode_tbcd("001010123456789")

print("Encoded TBCD:", encoded)