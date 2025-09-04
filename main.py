def insertion_sort(tablica):
    print("===== Insert Sort =====")
    print(f"Tablica {tablica}")
    print("")
    for j in range(1, len(tablica)):
        x = tablica[j]
        i = j-1
        while (i >= 0 and tablica[i] > x):
            print(f"i: {i}, check {tablica[i]} > {x}\nElem x: {x}, Elem tab[i]: {tablica[i]}, Elem tab[i+1]: {tablica[i+1]}")
            tablica[i+1] = tablica[i]
            print(f"Stan tablicy inside: {tablica}")
            i = i - 1
        # break_sign = "" if tablica[i] > x else "break"
        # print(f"i: {i}, check {tablica[i]} > {x} {break_sign}")
        tablica[i+1] = x
        print(f"Stan tablicy outside: {tablica}")
        print("")




def selection_sort(tablica):
    print("==== Selection sort =====")
    print(f"Tablica {tablica}")
    for i in range(0, len(tablica)-1):
        print("")
        print(f"i: {i}" )
        x = i
        for j in range(i+1, len(tablica)):
            print(f"\tj:{j}/{len(tablica)-1}")
            print(f"\tCheck {tablica[j]} < {tablica[x]}: {tablica[j] < tablica[x]}")
            if tablica[j] < tablica[x]:
                print(f"\tNew smallest [{tablica[j]}] at index {j}")
                x = j
        x_elem = tablica[x]
        i_elem = tablica[i]
        print(f"swap: [{x_elem}] with [{i_elem}]")
        tablica[x] = i_elem
        tablica[i] = x_elem
        print(f"Stan tablicy: {tablica}")
        print(f"Sorted {tablica[:i+1]}, unsorted {tablica[i+1:]}")
    print(f"Tablica posortowana {tablica}")



test_1 = [1, 2, 3, 4, 5]
test_2 = [5, 4, 3, 2, 1]
test_3 = [4, 1, 3, 5, 2]

# insertion_sort(test_3)
selection_sort(test_3)




