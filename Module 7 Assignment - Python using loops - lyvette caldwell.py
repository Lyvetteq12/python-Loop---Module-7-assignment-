numbers = [34, 42, 6, 2, 10, 28, 17, 3, 46, 53, 25, 68, 87, 44]

for idx, value in enumerate(numbers):
    if value % 2 == 0:
        result = "even"

    else:

        result = "odd"


    print(str(value) + "is" + result)
