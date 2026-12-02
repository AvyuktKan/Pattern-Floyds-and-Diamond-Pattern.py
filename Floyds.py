def print_floyds_triangle(rows):
    num = 1
    for i in range(1, rows + 1):
        for _ in range(i):
            print(num, end=" ")
            num += 1
        print()

print_floyds_triangle(5)