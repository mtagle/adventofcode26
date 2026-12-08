from collections import deque

SEED = "krdhjtcf"
START = 1589
LENGTH = 16
ADDITION = 100000000000000

def gen_password(seed:str, password_start:int, password_length:int, step:int=0) -> str:
    current_password_plant = seed # it grows from a seed, it's a plant


    n = step -1
    while len(current_password_plant) < password_start + password_length:
        step = n+1
        print(f"step # {step}")
        growth = current_password_plant[n:n+step][::-1]
        current_password_plant = current_password_plant + growth
        n +=1

    return current_password_plant[password_start:password_start+password_length]

def gen_password_efficient(seed: str, password_start: int, password_length: int) -> str:
    # q: how many iterations will we need to generate before we are done?
    starting_length = len(seed)
    current_length = starting_length
    iter_count = 0
    last3_lengths = deque()
    while current_length < password_start + password_length:
        # each iteration we add iter_count+1 characters...
        current_length += iter_count+1
        last3_lengths.append(current_length)
        if len(last3_lengths) > 3:
            last3_lengths.popleft()
        iter_count+=1

    print(f"{iter_count} iterations required" )
    print(f"the password will be within the first {2*iter_count-1} characters")

    # limited generation:
    n = 0
    current_password_plant = seed
    while len(current_password_plant) < 2*iter_count-1:
        step = n+1
        growth = current_password_plant[n:n+step][::-1]
        current_password_plant = current_password_plant + growth
        n +=1
    print(len(current_password_plant))

    print("huzzah this has promise!")

    # generate the last two "steps"
    skip_len =last3_lengths.popleft() # final length before we gen the two last steps (which include the final password)
    print(skip_len)
    new_start = password_start - skip_len
    print(new_start)

    # generate the last two steps...:
    crown = "" # of a tree... get it?
    for step in [iter_count-1, iter_count]:
        n = step -1
        growth = current_password_plant[n:n+step][::-1]
        crown+= growth

    print(len(crown))

    # oookay, lets pull the password outta here
    ans = crown[new_start:new_start+password_length]
    print(ans)
    return 

"""
NOTES
okay, obviously, this is not optimal enough for part 2

some very tiny optimizations could include:
truncating the front of the string?
The password length is also VERY short. 
most of the middle is useless and will never be relevant. it's just padding to get to the real answer.
once the step no. exceeds the length, the whole password would be in that bit. we don't really need the prev.
except to be around for the copied parts.
we only step forward 2 characters every step...
I was going to say 
"i'm not sure how far we need to actually keep track to make sure we keep all the copied letters..."
but that's not true! we can predict how many steps we will need

if we need, say, 11 iterations.
then the biggest/last chunk we select from the copy step is [10:10+11]
so, we only need to gen to char 21
so, we can just generate up to that point...
and then, just generate the new bit independently
(ps: we need to keep track of the last TWo chunks, because we might get unlucky and we span across chunks)
(and keep track of our "fake" length, so when we get to the end we can just pull it out of there)
is this efficient enough???
also, actually, other than these last two chunks... we don't actually need to generate ANYTHING.
we can skip forward to the last 2 iterations. because they are predictable.

"""

def main():
    print(gen_password_efficient(SEED, START+ADDITION-1, LENGTH))

if __name__ == "__main__":
    main()