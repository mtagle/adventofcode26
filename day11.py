from collections.abc import Callable
from typing import Optional
import time
from bisect import bisect_left

from heapq import merge


TINY_PROGRAM = """
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""

SMALL_PROGRAM = """
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""

BIG_PROGRAM = """
acc = acc + 856834084
acc = -64598132486957 - acc if acc < -31964533610443
acc = 28330784585947 - acc if acc > 14305638527133
acc = acc + -708
acc = acc + 22820313282872 if acc < -9010405803765
acc = 4777562160426 - acc if acc > 2381468987551
acc = acc + -892686878018 if acc < -381444178719
acc = acc + -775
acc = acc + -786228991763 if acc < -4394429554864
acc = acc + 969
acc = acc + -154666091103 if acc < -8675728618309
acc = -8510956637712 - acc if acc < -4286607702710
acc = acc + 305
acc = -1917281955440 - acc
acc = acc + -287947958009 if acc < 14743451935
acc = acc + 734746892074 if acc > 1330568430808
acc = acc + -302541079694 if acc < 365924297777
acc = -1773024101027 - acc if acc < -902024624248
acc = acc + -135
acc = acc + -238942390412 if acc < 870341607542
acc = 1921369418571 - acc
acc = 1921369419206 - acc if acc > 965589433904
acc = acc + 54278699810 if acc > 334095668945
acc = acc + 383
acc = acc + 1044761502709 if acc < -53720584164
acc = acc + -26640026049 if acc < 369291087919
acc = 912190907405 - acc
acc = acc + 24268518929 if acc > 15952541216
acc = 936459426131 - acc if acc > 466516656679
acc = 385542099776 - acc
acc = acc + 40298511183 if acc > 72616443463
acc = 425840611020 - acc if acc > 214185123001
acc = 130984755476 - acc
acc = acc + 491
acc = acc + 14830630251 if acc > -35695165574
acc = 145815386668 - acc if acc > 72712616538
acc = acc + -527
acc = -6127157574 - acc
acc = acc + -13302765162 if acc < -75822673397
acc = -19429921401 - acc
acc = acc + 7190034076 if acc > -76112335086
acc = acc + -86205457007 if acc > -5986554912
acc = acc + -6533556593 if acc < -86183951853
acc = -104978900241 - acc
acc = acc + 831
acc = acc + 7886098176 if acc > -92012809310
acc = acc + 50298732592 if acc < -48466712523
acc = acc + -598
acc = acc + 1512323016 if acc > -636010148
acc = acc + 25751023205 if acc < -22660370990
acc = acc + -434221306 if acc < -11781920793
acc = acc + 342
acc = -19964943281 - acc if acc < -9966067387
acc = acc + 742202322 if acc > 94538364
acc = -6136011005 - acc
acc = acc + -844
acc = -6136011779 - acc if acc < -3077634655
acc = acc + -3397919901 if acc > 341858066
acc = acc + 147212032 if acc > 303512401
acc = -2538146023 - acc if acc < -1271234953
acc = -766584118 - acc
acc = acc + 863890572 if acc < -384203253
acc = acc + 21730840 if acc > -117849653
acc = 119037052 - acc
acc = acc + 357
acc = acc + -448559237 if acc > 59620394
acc = acc + 30878769 if acc > -227270991
acc = acc + -635
acc = acc + 238900747 if acc < -149208204
acc = acc + -10891191 if acc < -71550721
acc = acc + 2
acc = -70634350 - acc
acc = acc + 126564330 if acc < -35312886
acc = acc + 994
acc = acc + 9071874 if acc > 51909446
acc = 65003866 - acc
acc = acc + -198
acc = acc + 14125195 if acc > 100541482
acc = 77379821 - acc if acc > 38689910
acc = acc + 343
acc = 3151347 - acc
acc = acc + -36903124 if acc > 1486547
acc = acc + 3516871 if acc > -24194318
acc = acc + 20276882 if acc < -15149740
acc = acc + -572
acc = -9959460 - acc
acc = acc + 382119 if acc > -4546616
acc = -9577131 - acc if acc < -4788565
acc = acc + -30744 if acc < 989575
acc = 865533 - acc
acc = acc + 462549 if acc > -2082684
acc = 1327717 - acc
acc = 1327765 - acc if acc > 663882
acc = acc + -355119 if acc < 371430
acc = -4510478 - acc
acc = -4510045 - acc if acc < -2255022
acc = -1590707 - acc if acc < -795353
acc = acc + 55918 if acc > -612894
acc = acc + 106
acc = -75073 - acc
acc = acc + -751947 if acc > -37626
acc = acc + 31408 if acc > -605377
acc = -795401 - acc
acc = acc + -321
acc = -795667 - acc if acc < -397833
acc = acc + 2642 if acc > -319045
acc = acc + 565
acc = acc + 21628 if acc > 2897
acc = acc + 283
acc = -390105 - acc if acc < -195052
acc = acc + 100303 if acc < -94434
acc = acc + -9298 if acc < -50075
acc = -97355 - acc
acc = acc + -8326 if acc < -9243
acc = -105869 - acc if acc < -52934
acc = acc + 5909 if acc > -16652
acc = acc + -418
acc = -41408 - acc
acc = acc + 32768 if acc < -20823
acc = acc + -824
acc = -10621 - acc
acc = acc + -46
acc = -9964 - acc
acc = acc + -37
acc = -9195 - acc if acc < -4597
acc = 6560 - acc
acc = acc + -981
acc = 3778 - acc
acc = acc + -125
acc = 2739 - acc
acc = acc + -8192 if acc > 1070
acc = acc + 569
acc = -4376 - acc
acc = acc + 95
acc = -3165 - acc
acc = acc + 173
acc = -2335 - acc if acc > -1168
acc = -5607 - acc
acc = acc + 2048 if acc < -2391
acc = -2735 - acc if acc < -1367
acc = acc + -410
acc = -1817 - acc
acc = acc + -411
acc = -1615 - acc
acc = -1305 - acc if acc > -653
acc = -1817 - acc if acc < -908
acc = acc + -913
acc = -3733 - acc
acc = acc + -128 if acc > -2040
acc = acc + 539
acc = -3834 - acc
acc = acc + -351
acc = -4921 - acc
acc = acc + -86
acc = -4773 - acc if acc < -2386
acc = -4510 - acc
acc = acc + -662
acc = -5293 - acc
acc = acc + -223
acc = acc + 32 if acc < -2698
acc = -4991 - acc
acc = acc + -549
acc = -5177 - acc
acc = acc + 241
acc = -4087 - acc
acc = acc + -16 if acc > -2009
acc = acc + 547
acc = -1976 - acc
acc = acc + -168
acc = -381 - acc
acc = acc + -996
acc = -1405 - acc if acc > -703
acc = -575 - acc
acc = acc + 793
acc = 1074 - acc
acc = acc + 543
acc = 738 - acc
acc = acc + -4 if acc > 45
acc = acc + 156
acc = 1084 - acc
acc = acc + -572
acc = 1127 - acc
acc = acc + 683
acc = acc + -2 if acc > 1497
acc = 2993 - acc if acc > 1496
acc = 2618 - acc
acc = acc + -226
acc = 2071 - acc
acc = acc + -45
acc = 3156 - acc
"""

"""
part 2 thinking.
we need to go backwards.
lets look at last couple lines of the small program (modified to make it easier to see what's happening)
`acc5 = acc6 + 1 if acc6 > 2380
acc4 = 4765 - acc5 if acc5 < 2382
acc3 = acc4 + -1 if acc4 < 2384
acc2 = 4769 - acc3 if acc3 < 2385
acc1 = acc2 + -359`

so the non-conditionals are deterministic. We just flip the operation, ie, for the last line, we already know what
we want acc1 to be (2026)
so flip it to solve for acc2:
acc2 = acc1 - -359 (generify this, so we can use the same operator...) acc2 = acc1 + -1*(-359)
so, for the example, we know acc2 = 2026 + 359 = 2385

now, the next line, we have a conditional...
`acc2 = 4769 - acc3 if acc3 < 2385`
what do we do here?
it is possible that we split.
we know we want acc2 to be 2385
if acc3 = acc2 = 2385, then we do not meet the conditional and nothing changes, so, cool.
BUT! we also need to check if we can solve it with the conditional.
acc2 = 4769 - acc3
acc3 = 4769 - acc2 = 4769 - 2385 = 2384 2384 < 2385 so this is possible!
so for acc3 we have 2 options: [2384, 2385]


hm, okay, so it turns out that exponentials of 2 uh, get really big really fast.
so, i feel like there must be a way to split our candidates into 2 parts? not re-run every single one? maybe???
or maybe: run through it, trying to get the SMALLEST possible starting number
then run through it, trying to get the LARGEST possible starting number
then iterate from smallest to largest, going through the program normally, keeping track of what ended up at
our goal and what didn't. is this feasible???

okay, the range is like. very large... `74 228 657` at line 111.

what we actually need to know is: does this conditional cause a split, or no?
but, can we know that without knowing the numbers?

lets look at the conditonal example line again:
`acc2 = 4769 - acc3 if acc3 < 2385`

so, in actuality, acc2 could be a number of different "goals". 
can we divide them up so we don't have to run through every one?

okay, okay, new tactic.
backwards again
so we have some list of goals.
we can think of these as points on a number line.
when we do a reverse add/subtract
we just move everything on the number line
and then, if we have a conditional...
for every number on the number line that meets the conditional
we also keep the old number.

so, what if our numbers are sorted?
so we have some list...
[1,2,3,4,5] for simplicity sake
then we have something like
acc = acc +2 if acc > 1
(the reverse here is acc = acc -2)
so we move everything back on the number line by 2...
(not actually, as previously mentioned, that's too slow.)
(but just imagine!!!)
so we have 2 lists here...
[1,2,3,4,5] if the conditional is not met 
[-1,0,1,2,3] if the conditional is met
in the original list, we only care about those that do not meet the conditional: >= 1
in the second list, we only care about those that do meet the conditional: > 1
or, since we don't actually want to generate the second list
in the first list, we only care about those that meet the conditional > 3

so, combining those, in the first list, we only care about those that > 1 and >3

so, in this case this is disjoint but there could be overlap and that's where we get the bifurcation.

my brain hurts ;_;
"""                      

def add_operator(x: int, conditional: Optional[Callable[[int], bool]]):
    # note: this is calculating, not storing... 
    return lambda acc : acc + x if not conditional or conditional(acc) else acc

def subtract_operator(x: int, conditional: Optional[Callable[[int], bool]]):
    return lambda acc: x - acc if not conditional or conditional(acc) else acc

def conditional_gt(check_value:int):
    return lambda acc: (acc > check_value)

def conditional_lt(check_value:int):
    return lambda acc: (acc < check_value)

def parse_program(program_text: str):
    program_lines = program_text.strip().split('\n')
    program = []
    for program_line in program_lines:
        tokens = program_line.split(' ')
        conditional = parse_conditional(tokens)
        if tokens[3] == '+':
            operation = add_operator(int(tokens[4]), conditional)
        else: # -
            operation = subtract_operator(int(tokens[2]), conditional)
        program.append(operation)
    return program

def parse_conditional(tokens: list[str]):
    """
    return a conditional or none if there is no conditional
    """
    if len(tokens) > 5:
        # there is a conditional
        if tokens[7] == '<':
            conditional = conditional_lt(int(tokens[8]))
        else:  # >
            conditional = conditional_gt(int(tokens[8]))
        return conditional
    else:
        return None

def run_program(item_number: int, program):
    acc = item_number
    for program_line in program:
        acc = program_line(acc)
    return acc

"""

[5,6, 7, 8, 9, 10]
acc = acc +5 if acc > 3
[]
ranges? ie start,end = 5, 10
then we do the addition, ie: say we are adding 5 or reverse adding... so subtracting
start, end = 0, 5
then, lets say the condition is > 3?
if the conditional is met for the new value, we keep it
if the conditional is not met for the old value, we keep it
so here... conditional is met for new value for [4,5]
conditional is not met (<=3) met for old value for no values (no values <=3)
so... this should result in the range [4,5]?? is that right? yes!
because [5,6,7,8] are not actually possible, it turns out
that's how we end up with a smaller thing.
if acc <= 3
we keep it the same. but nothing in the result (that we "started" with) is <=3
so, we must have ended up at [5,10] with something > 3
and the only way that is possible is if we were [4,5] (+5) = [9,10]

so, conditional applied to new values
inverse conditional applied to old values


"""

class RangeIncl():
    def __init__(self, min, len):
        self.min = min
        self.len = len # how many numbers this covers

    @property
    def max(self):
        return self.min + self.len -1

    @staticmethod
    def from_min_max(min:int, max:int):
        return RangeIncl(min, max-min+1)

    def subtract_from(self, x:int) -> 'RangeIncl':
        # yes, these are intentionally flipped!!!
        return RangeIncl(x-self.max, self.len)

    def add(self, x:int) -> 'RangeIncl':
        return RangeIncl(self.min+x, self.len)

    def limit_gt(self, x:int) -> Optional['RangeIncl']:
        if x >= self.min:
            if x >= self.max:
                return None
            else:
                return RangeIncl.from_min_max(x+1, self.max)
        else:
            return self

    def limit_gte(self, x:int) -> Optional['RangeIncl']:
        if x > self.min:
            if x > self.min:
                return None
            else:
                return RangeIncl.from_min_max(x, self.max)
        else:
            return self

    def limit_lt(self, x:int) -> Optional['RangeIncl']:
        if x <= self.max:
            if x <= self.min:
                return None
            else:
                return RangeIncl.from_min_max(self.min, x-1)
        else:
            return self

    def limit_lte(self, x:int) -> Optional['RangeIncl']:
        if x < self.max:
            if x < self.min:
                return None
            else:
                return RangeIncl.from_min_max(self.min, x)
        else:
            return self

    def get_f_for_cond(self, conditional: str) -> Callable[[int], Optional['RangeIncl']]:
        map = {
            '<': self.limit_lt,
            '<=': self.limit_lte,
            '>': self.limit_gt,
            '>=': self.limit_gte
        }
        if conditional in map:
            return map[conditional]
        else:
            raise Exception(f"unknown conditional {conditional}")


    def joinable(self, other: 'RangeIncl') -> bool:
        """
        only valid if self.min <= other.min. otherwise, who knows
        I aint writing production ready code here, I'm making assumptions!!
        """
        return (self.max +1 >= other.min)

    def join(self, other: 'RangeIncl') -> 'RangeIncl':
        """
        only valid if this.joinable(other)
        """
        return RangeIncl.from_min_max(self.min, max(self.max, other.max))

    def length(self):
        return self.len

    def __repr__(self):
        return f"RangeIncl({self.min}, {self.len})"

    def __eq__(self, value):
        if isinstance(value, RangeIncl):
            return self.min == value.min and self.len == value.len
        return False



def explore_reverse_subtract(goals: list[int], x: int, conditional: Optional[Callable[[int], bool]]) -> set[int]:
    res = set()
    for goal in goals:
        conditional_met = subtract_operator(x, None)(goal)
        if conditional:
            conditional_not_met = goal
            # check if this is actually correct...
            if conditional(conditional_met):
                res.add(conditional_met)
            if not conditional(conditional_not_met):
                res.add(conditional_not_met)
        else:
            res.add(conditional_met)
    return res

def explore_reverse_add(goals: list[int], x: int, conditional: Optional[Callable[[int], bool]]) -> set[int]:
    res = set()
    all_cond_mets = []
    for goal in goals:
        conditional_met = add_operator(-x, None)(goal)
        all_cond_mets.append(conditional_met)
        if conditional:
            conditional_not_met = goal
            # check if this is actually correct...
            if conditional(conditional_met):
                res.add(conditional_met)
            if not conditional(conditional_not_met):
                res.add(conditional_not_met)
        else:
            res.add(conditional_met)
    return res

def explore_execute_reverse_program(item_number: int, program_text: str) -> set[int]:
    program_lines = program_text.strip().split('\n')
    program_lines.reverse()
    res = [item_number]
    for n, program_line in enumerate(program_lines):
        tokens = program_line.split(' ')
        conditional = parse_conditional(tokens)
        if tokens[3] == '+':
            res = explore_reverse_add(res, int(tokens[4]), conditional)
        else: # -
            res = explore_reverse_subtract(res, int(tokens[2]), conditional)
    res_l = list(res)
    res_l.sort()
    return res_l

def reverse_conditional(conditional: str): 
    map = {
        '<' : '>=',
        '>' : '<=',
        '<=' : '>',
        '>=' : '<'
    }
    if conditional in map:
        return map[conditional]
    else:
        raise Exception(f"unknown conditional {conditional}")

def apply_conditional_to_ranges(ranges: list[RangeIncl], conditional: str, y: int) -> list[RangeIncl]:
    # another optimization... we can use bisect or something here.
    # because... again. the lists are sorted.
    new_ranges = []
    if conditional[0] == '<':
        idx = bisect_left(ranges, y, key=lambda r: r.max)
        new_range = ranges[idx].get_f_for_cond(conditional)(y) if idx < len(ranges) else None
        truncated_ranges = ranges[:idx]
        if new_range:
            truncated_ranges.append(new_range)
        return truncated_ranges
    else: # conditional[0] == '>':
        idx = bisect_left(ranges, y, key=lambda r: r.min)
        new_range = ranges[idx].get_f_for_cond(conditional)(y) if idx < len(ranges) else None
        truncated_ranges = ranges[idx+1:]
        if new_range:
            truncated_ranges.insert(0, new_range)
        return truncated_ranges


def handle_conditional(original_ranges, applied_ranges, conditional, y):
    # apply conditional to applied
    # apply inverted conditional to original

    invert_cond = reverse_conditional(conditional)

    start = time.perf_counter()
    a = apply_conditional_to_ranges(applied_ranges, conditional, y)
    b = apply_conditional_to_ranges(original_ranges, invert_cond, y)
    end = time.perf_counter()
    print(f"   applied conditionals to 2 ranges each len ({len(original_ranges)})  in {end - start:.4f} seconds")

    # so now we need to interleave a and b... 
    # actually, I am NOT convinced that these end up sorted. so uh, lets just use a built in.
    # that sounds good to me!!
    # and then we can go through them and combine as necessary.

    # TODO: another optimization.
    # here we are sorting
    # and then trying to merge adjacent ranges
    # uh, but this is kind of doing the same thing twice (which is going over the list(s) twice)
    # we could do the sort/merge in pass through each list.
    start = time.perf_counter()
    new_merge = merge_ranges(a, b)
    end = time.perf_counter()
    print(f"  merged {len(a) + len(b)} elements in {end - start:.4f} seconds")
    return new_merge

def merge_ranges(a: list[RangeIncl], b: list[RangeIncl]) -> list[RangeIncl]:
    # if either a or b is empty, we just can return
    # (ranges are only mergable if they came from different sources)

    if not a or not b:
        return a if a else b

    combined_ranges = []
    a_idx = 0
    b_idx = 0
    if a[0].min < b[0].min:
        prev_range = a[0]
        a_idx = 1
    else:
        prev_range = b[0]
        b_idx = 1

    while a_idx < len(a) or b_idx < len(b):
        # get next smallest range 
        reached_end_of_b = (b_idx == len(b))
        reached_end_of_a = (a_idx == len(a))

        # I am a thousand percent struggle-bussing on how to make this work in a concise
        # conditional. so. here we are, I guess.
        if reached_end_of_b:
            current_range = a[a_idx]
            a_idx += 1
        elif reached_end_of_a:
            current_range = b[b_idx]
            b_idx += 1
        elif a[a_idx].min < b[b_idx].min:
            current_range = a[a_idx]
            a_idx += 1
        else:
            current_range = b[b_idx]
            b_idx += 1

        if prev_range.joinable(current_range):
            prev_range = prev_range.join(current_range)
        else:
            combined_ranges.append(prev_range)
            prev_range = current_range
    combined_ranges.append(prev_range)
    return combined_ranges


def reverse_add(sorted_ranges: list[RangeIncl], x:int, conditional_tokens: Optional[list]):
    start = time.perf_counter()
    applied_sorted_ranges = [range.add(-x) for range in sorted_ranges]
    end = time.perf_counter()
    print(f"   applied function to {len(sorted_ranges)} elements in {end - start:.4f} seconds")
    if not conditional_tokens:
        return applied_sorted_ranges
    else:
        return handle_conditional(sorted_ranges, 
                                  applied_sorted_ranges, 
                                  conditional_tokens[0], 
                                  int(conditional_tokens[1]))

def reverse_subtract(sorted_ranges: list[RangeIncl], x:int, conditional_tokens: Optional[list]):
    start = time.perf_counter()
    applied_sorted_ranges = [range.subtract_from(x) for range in reversed(sorted_ranges)]
    end = time.perf_counter()
    print(f"   applied function to {len(sorted_ranges)} elements in {end - start:.4f} seconds")
    if not conditional_tokens:
        return applied_sorted_ranges
    else:
        return handle_conditional(sorted_ranges, 
                                  applied_sorted_ranges, 
                                  conditional_tokens[0], 
                                  int(conditional_tokens[1]))




def execute_reverse_program(item_number: int, program_text: str) -> list[RangeIncl]:
    program_lines = program_text.strip().split('\n')
    program_lines.reverse()
    res = [RangeIncl(item_number, 1)]
    for program_line in program_lines:
        tokens = program_line.split(' ')
        conditional = tokens[7:]
        print(program_line)
        if tokens[3] == '+':
            res = reverse_add(res, int(tokens[4]), conditional)
        else: # -
            res = reverse_subtract(res, int(tokens[2]), conditional)

    print (res)
    return res

def sum_lengths_of_ranges(ranges: list[RangeIncl]) -> int:
    sum = 0
    for range in ranges:
        sum += range.length()
    return sum


def main():

    print(sum_lengths_of_ranges(execute_reverse_program(2026, SMALL_PROGRAM)))
    #print("explore version...:")
    #print(explore_execute_reverse_program(2026, TINY_PROGRAM))

    # acc = acc +5 if acc > 3
    # [1,2,3, 4, 5]
    #print(reverse_add([5,6,7,8, 9, 10], 5, conditional_gt(3)))

    """
    parsed_program = parse_program(SMALL_PROGRAM)
    acc_final = run_program(412, parsed_program)
    print(acc_final)
    """



if __name__ == "__main__":
    main()

