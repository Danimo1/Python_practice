import random

def generate_lotto():
    numbers = random.sample(range(1,45),6)
    numbers.sort()
    return numbers

def main():
    print("generate lotto")
    count = int(input("count number"))

    for i in range(count):
        lotto_numbers = generate_lotto()
        print(lotto_numbers)
    
main()