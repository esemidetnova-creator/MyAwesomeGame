def move_zeros(numbers):
    result = []
    zeros = []

    for number in numbers:
        if number == 0:
            zeros.append(number)
        else:
            result.append(number)

    result.extend(zeros)
    return result
