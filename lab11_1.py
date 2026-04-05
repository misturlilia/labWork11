my_str = input("Вкажіть ряд чисел: ")
list = my_str.split()
my_list = []
for char in list:
    my_list.append(int(char))

#1
def f_quick_sort(my_list):
    if len(my_list) <= 1:
        return my_list
    
    first_value = my_list[0]
    
    smaller = []   
    equal = []    
    greater = []   

    for x in my_list:
        if x < first_value:
            smaller.append(x)
        elif x == first_value:
            equal.append(x)
        else:
            greater.append(x)
    
    return f_quick_sort(smaller) + equal + f_quick_sort(greater)

#2
def f_find_element(my_list, value):
    for i in range(len(my_list)):
        if my_list[i] == value:
            return i  
    return -1 

# 3
def f_find_five_min(my_list):
    sorted_list = f_quick_sort(my_list)
    result = []

    for i in range(5):
        if i < len(sorted_list):
            result.append(sorted_list[i])
    return result

#4
def f_average(my_list):
    if len(my_list) == 0:
        return None  
    total = 0
    for x in my_list:
        total += x
    return total / len(my_list)

#5
def f_unique_list(my_list):
    result = []
    for x in my_list:
        if x not in result:
            result.append(x)
    return result

print(f"Швидке сортування: {f_quick_sort(my_list)}")
print(f"Пошук елемента 3: {f_find_element(my_list, 3)}")
print(f"Перші 5 мінімальних: {f_find_five_min(my_list)}")
print(f"Середнє арифметичне: {f_average(my_list)}")
print(f"Список без повторів: {f_unique_list(my_list)}")
