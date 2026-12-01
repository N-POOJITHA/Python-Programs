def second_largest(numbers):
    l=numbers[0]
    sl=numbers[0]
    for num in numbers:
        if num>l:
            sl=l
            l=num
        elif num>sl and num!=l:
            sl=num

    return sl


numbers=[10,25,7,42,25,30]
result = second_largest(numbers)

print("Second Largest is:",result)