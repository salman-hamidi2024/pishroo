import random 

def random_num(integer= 5):
    first_num = random.randrange(1,10)
    second_num = random.randrange(1,10)
    third_num = random.randrange(1,10)
    fourth_num = random.randrange(1,10)
    fiveth_num = random.randrange(1,10)
    randomcode = f'{first_num}{second_num}{third_num}{fourth_num}{fiveth_num}'
    return randomcode
