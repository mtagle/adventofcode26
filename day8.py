SEED = "abcde"
START = 60
LENGTH = 8
ADDITION = 100000000000000

def gen_password(seed:str, password_start:int, password_length:int) -> str:
    current_password_plant = seed # it grows from a seed, it's a plant

    n = 0
    while len(current_password_plant) < password_start + password_length:
        step = n+1
        growth = current_password_plant[n:n+step][::-1]
        current_password_plant = current_password_plant + growth
        n +=1

    return current_password_plant[password_start:password_start+password_length]

def main():
    print(gen_password(SEED, START+ADDITION-1, LENGTH))

if __name__ == "__main__":
    main()