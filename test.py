import random

list_of_letters = list((chr(c) for c in range(65, 91)))
values = [1, 3, 3, 2, 1, 4, 2, 4, 1, 8, 5, 1, 3, 1, 1, 3, 10, 1, 1, 1, 1, 4, 4, 8, 4, 10]

values_of_letters = dict(zip(list_of_letters, values))

print()