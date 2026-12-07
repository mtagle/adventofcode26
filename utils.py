def str_to_list(str, sep=None, cast_method=None):
    l = str.split(sep=sep)
    if cast_method:
        return [cast_method(e) for e in l]
    else:
        return l

def elem_counts(l):
    elem_counts_dict = {} # mapping of element to number of times it appears in arr
    for e in l:
        if e in elem_counts_dict:
            elem_counts_dict[e] += 1
        else:
            elem_counts_dict[e] = 1

    return elem_counts_dict

class CartCoords:
    def __init__(self, x:int, y: int):
        self.x = x
        self.y = y

    def point_between(self, other: 'CartCoords'):
        return CartCoords(
            (abs(self.x-other.x)//2) + min(self.x, other.x),
            (abs(self.y-other.y)//2) + min(self.y, other.y))

    def add(self, other: 'CartCoords'):
        return CartCoords(self.x + other.x, self.y + other.y)

    def __repr__(self):
        return f"CartCoords({self.x},{self.y})"

    def __str__(self):
        return f"({self.x},{self.y})"

    def __hash__(self):
        hash((self.x, self.y))
    