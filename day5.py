"""
operations:

[*8] [oct] [0->9] [*7] [/2] [1->9] [bksp] [3] [2]

lets make these functions

I am.. concerned about part 2! lets make as many of these as generic as possible
so like, *A should be a function that, given a value, returns a function that does *A for that value.
"""

def oct_b(value):
    return int(oct(value)[2:])

def bksp(value):
    return int(str(value)[0:-1] or 0)

def mul_f(a):
    return lambda value: value * a

def div_f(a):
    return lambda value: value // a

def convert_f(a, b):
    return lambda value : int(str(value).replace(str(a), str(b)))

def append_f(a):
    return lambda value : value * 10 + a

# [*8] [oct] [0->9] [*7] [/2] [1->9] [bksp] [3] [2]
BUTTONS = [mul_f(8), oct_b, convert_f(0,9), mul_f(7), div_f(2), convert_f(1,9), bksp, append_f(3), append_f(2)]

def find_all_in_n_presses(n):
    reachable_numbers = set()
    current_level_numbers = {0} # we start at 0
    reachable_numbers.update(current_level_numbers)

    for _ in range(n):
        next_level_numbers = explode(current_level_numbers)
        reachable_numbers.update(next_level_numbers)
        current_level_numbers = next_level_numbers

    return reachable_numbers

def find_all_in_n_presses_recursive(n):
    return magic_recursion_function(0, n)


def find_all():
    reachable_numbers = {0}
    new_numbers = {0}

    while True:
        next_level_numbers = explode(new_numbers, safe=True)
        # did we get any new results?
        new_next_level_numbers = next_level_numbers.difference(reachable_numbers)
        if len(new_next_level_numbers) > 0:
            # then we need to go again!
            reachable_numbers.update(new_next_level_numbers)
            new_numbers = new_next_level_numbers
        else:
            # if we didn't find anything new, we won't!
            break

    return reachable_numbers

def find_all_recursive():
    import sys
    sys.setrecursionlimit(10000)

    reachable_numbers_acc = {0}
    magic_recursion_function_part2(0, reachable_numbers_acc)
    return reachable_numbers_acc

def explode(prev_results, safe=True):
    next_results = set()
    for prev_result in prev_results:
        for button in BUTTONS:
            next_result = button(prev_result)
            if safe and len(str(next_result)) > 4:
                continue # do nothing
            print (f"{prev_result} -> {button} -> {next_result}")
            next_results.add(next_result)

    return next_results


def magic_recursion_function(current_value, max_presses):
    reachable_numbers = set()
    if max_presses == 0:
        return reachable_numbers
    for button in BUTTONS:
        after_press_value = button(current_value)
        reachable_numbers.add(after_press_value)
        more_reachable_numbers = magic_recursion_function(after_press_value, max_presses-1)
        reachable_numbers.update(more_reachable_numbers)
    return reachable_numbers


def magic_recursion_function_part2(current_value, reachable_numbers_acc: set):
    for button in BUTTONS:
        after_press_value = button(current_value)
        if len(str(after_press_value)) <= 4 and after_press_value not in reachable_numbers_acc:
            # it's a new number!
            reachable_numbers_acc.add(after_press_value)
            magic_recursion_function_part2(after_press_value, reachable_numbers_acc)


def main():
    """
    reachable_numbers = find_all()
    print(reachable_numbers)
    print(sum(reachable_numbers))
    """
    """
    reachable_numbers = find_all_in_n_presses_recursive(3)
    print(reachable_numbers)
    print(sum(reachable_numbers))
    """
    reachable_numbers = find_all_recursive()
    print(reachable_numbers)
    print(sum(reachable_numbers))

if __name__ == "__main__":
    main()













