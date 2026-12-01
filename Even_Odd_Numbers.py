def separate_even_odd(numbers):
    even = []
    odd = []

    for num in numbers:
        if num % 2 == 0:
            even.append(num)
        else:
            odd.append(num)

    return even, odd


# Main program
numbers = [10, 15, 20, 25, 30, 35, 40, 45]

even_numbers, odd_numbers = separate_even_odd(numbers)

print("Original List:", numbers)
print("Even Numbers:", even_numbers)
print("Odd Numbers:", odd_numbers)