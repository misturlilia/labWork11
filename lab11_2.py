my_str = input("Вкажіть ряд чисел: ")
list = my_str.split()
my_list = []
for char in list:
    my_list.append(int(char))

def f_compare_positive_sides(my_list):
    n = len(my_list)

    if n % 2 == 0:
        half_1 = n // 2
        half_2 = n // 2
    else:
        half_1 = (n // 2) + 1   
        half_2 = n // 2

    count_first = 0
    for i in range(half_1):
        if my_list[i] > 0:
            count_first += 1

    count_second = 0
    for i in range(half_1, half_1 + half_2):
        if my_list[i] > 0:
            count_second += 1

    if count_first > count_second:
        return "У першій половині більше додатних елементів"
    elif count_second > count_first:
        return "У другій половині більше додатних елементів"
    else:
        return "Кількість додатних елементів однакова"
    
print(f_compare_positive_sides(my_list))