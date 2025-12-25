#Обчислити добуток Р від’ємних елементів масиву з парними індексами, які не перевищують введеного числа L, і поділити всі додатні елементи на Р. У заданому масиві знайти максимальний та мінімальний елементи (функція) та відсортувати елементи масиву, що розташовані між мінімальним та максимальним елементом за зростанням.

def process_array(arr, L):
    P = 1
    has_negative = False

    for i in range(0, len(arr), 2):  # парні індекси
        if i <= L and arr[i] < 0:
            P *= arr[i]
            has_negative = True

    if not has_negative:
        P = 0

    if P != 0:
        for i in range(len(arr)):
            if arr[i] > 0:
                arr[i] /= P

    min_val = min(arr)
    max_val = max(arr)

    min_index = arr.index(min_val)
    max_index = arr.index(max_val)

    start = min(min_index, max_index) + 1
    end = max(min_index, max_index)

    middle_part = arr[start:end]
    middle_part.sort()
    arr[start:end] = middle_part

    return P, arr


n = int(input("Введіть кількість елементів масиву: "))
array = []

for i in range(n):
    array.append(float(input(f"Елемент {i}: ")))

L = int(input("Введіть L: "))

P, result_array = process_array(array, L)

print("Добуток P:", P)
print("Результуючий масив:", result_array)