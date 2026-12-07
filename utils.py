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

    def point_between(self, other: 'CartCoords') -> 'CartCoords':
        return CartCoords(
            (abs(self.x-other.x)//2) + min(self.x, other.x),
            (abs(self.y-other.y)//2) + min(self.y, other.y))

    def distance_to(self, other:'CartCoords') -> 'CartCoords':
        return CartCoords(other.x - self.x, other.y - self.y)

    def extends(self, other: 'CartCoords') -> 'CartCoords':
        distance_to = self.distance_to(other)
        return self.add(distance_to)

    def add(self, other: 'CartCoords') -> 'CartCoords':
        return CartCoords(self.x + other.x, self.y + other.y)

    def negate(self) -> 'CartCoords':
        return CartCoords(-self.x, -self.y)

    @staticmethod
    def parse_coords(str_repr)-> 'CartCoords':
        x_s, y_s = str_repr.split(',')
        return CartCoords(int(x_s), int(y_s))

    def __repr__(self):
        return f"CartCoords({self.x},{self.y})"

    def __str__(self):
        return f"({self.x},{self.y})"

    def __hash__(self):
        hash_v = hash((self.x, self.y))
        return hash_v

    def __eq__(self, value):
        return True if isinstance(value, CartCoords) and self.x == value.x and self.y == value.y else False
    