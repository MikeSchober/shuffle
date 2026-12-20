
import math
import random

def rand_shuffle(a, n = None):

    print(f'n: {n}')

    if n == 0: return

    l = len(a)
    stop = (len(a) - 1)

    if (n == None) and (l < 8):
        n = math.floor(l/2)
    elif (n == None):
        n = math.ceil(l/3)

    swap_index_one = random.randint(1,(stop - 1))
    swap_index_two = random.randint(0, stop)
    
    while swap_index_one == swap_index_two:
        swap_index_one = random.randint(1,(stop - 1))
        swap_index_two = random.randint(0, stop)

    temp = a[swap_index_one]
    a[swap_index_one] = a[swap_index_two]
    a[swap_index_two] = temp

    print(a)    
    rand_shuffle(a, (n - 1))

# rand_shuffle([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32])
l = [1,2,3,4,5,6,7]
print(f'original list: {l}')
rand_shuffle(l)
print(f'shuffled list: {l}')