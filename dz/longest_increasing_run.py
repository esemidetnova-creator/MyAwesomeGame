def longest_increasing_run(numbers):
    if not numbers:
        return 0

    current_length = 1 # Длина участка, который считаем сейчас
    best_length = 1 # Самая большая длина, которую пока нашли

    for index in range(1, len(numbers)):
        if numbers[index] > numbers[index - 1]:
            current_length += 1
        else:
            current_length = 1

        if current_length > best_length:
            best_length = current_length

    return best_length
