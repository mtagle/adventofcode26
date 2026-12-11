from enum import Enum

from collections import defaultdict

from typing import Optional


BOARD = """
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""

"""
notes/thought process...

if we have 2 traces that point to one trace, then we can fill in that trace.
from filing in that trace, we block other traces
if we have 2 traces that block one trace, then we can fill in that trace too
from filling in that trace, we point to other traces

we can keep a record of what spots have traces that point to it, 
or block it
and just loop over those
until we have no traces that are blocked or pointed to 2x
(edges are considered blocked on that side; corners blocked on 2 sides)
"""

class Direction(Enum):
    NORTH = 1
    SOUTH = 2
    EAST = 3
    WEST = 4

    def reverse(self):
        """
        return the reverse direction
        """
        if self == Direction.NORTH:
            return Direction.SOUTH
        elif self == Direction.SOUTH:
            return Direction.NORTH
        elif self == Direction.EAST:
            return Direction.WEST
        elif self == Direction.WEST:
            return Direction.EAST

    def __str__(self):
        return self.name

class Trace(Enum):
    DAMAGED = '.'
    OBSTRUCTION = '#'
    VERT = '|'
    HORZ = '-'
    SW = '7'
    SE = 'F'
    NW = 'J'
    NE = 'L'

    def blocks_dirs(self) -> list[Direction]:
        if self == Trace.DAMAGED:
            return []
        elif self == Trace.OBSTRUCTION:
            return [Direction.NORTH, Direction.SOUTH, Direction.EAST, Direction.WEST]
        elif self == Trace.VERT:
            return [Direction.WEST, Direction.EAST]
        elif self == Trace.HORZ:
            return [Direction.NORTH, Direction.SOUTH]
        elif self == Trace.SW:
            return [Direction.NORTH, Direction.EAST]
        elif self == Trace.SE:
            return [Direction.NORTH, Direction.WEST]
        elif self == Trace.NW:
            return [Direction.SOUTH, Direction.EAST]
        elif self == Trace.NE:
            return [Direction.SOUTH, Direction.WEST]

    def points_dirs(self) -> list[Direction]:
        if self == Trace.DAMAGED:
            return []
        elif self == Trace.OBSTRUCTION:
            return []
        elif self == Trace.VERT:
            return [Direction.NORTH, Direction.SOUTH]
        elif self == Trace.HORZ:
            return [Direction.WEST, Direction.EAST]
        elif self == Trace.SW:
            return [Direction.SOUTH, Direction.WEST]
        elif self == Trace.SE:
            return [Direction.SOUTH, Direction.EAST]
        elif self == Trace.NW:
            return [Direction.NORTH, Direction.WEST]
        elif self == Trace.NE:
            return [Direction.NORTH, Direction.EAST]

    @staticmethod
    def from_dirs(dir1: Direction, dir2: Direction):
        if {dir1, dir2} == {Direction.NORTH, Direction.SOUTH}:
            return Trace.VERT
        elif {dir1, dir2} == {Direction.NORTH, Direction.WEST}:
            return Trace.NW
        elif {dir1, dir2} == {Direction.NORTH, Direction.EAST}:
            return Trace.NE
        elif {dir1, dir2} == {Direction.SOUTH, Direction.WEST}:
            return Trace.SW
        elif {dir1, dir2} == {Direction.SOUTH, Direction.EAST}:
            return Trace.SE
        elif {dir1, dir2} == {Direction.EAST, Direction.WEST}:
            return Trace.HORZ

    # this is not an enum anymore but I am in way too deep!
    def base_print_time(self):
        if self == Trace.OBSTRUCTION or self == Trace.DAMAGED:
            return 0
        elif self == Trace.VERT:
            return 2
        elif self == Trace.HORZ:
            return 3
        elif self == Trace.SE:
            return 5
        elif self == Trace.SW:
            return 7
        elif self == Trace.NE:
            return 11
        elif self == Trace.NW:
            return 13


class Board():
    def __init__(self, board_str: str):
        board_lines = board_str.strip().split("\n")
        self.board: list[list[Trace]] = []
        for line in board_lines:
            self.board.append([Trace(e) for e in line])
        self.height = len(self.board)
        self.width = len(self.board[0])

    def get_trace(self, x: int, y:int) -> Trace:
        return self.board[y][x]

    def get_direction_from_loc(self, x: int, y:int, direction: Direction) -> Optional[tuple[int, int]]:
        """
        return the (x,y) coords for the location in the given direction from the given x,y coords.
        if this is not a valid location on the board, return None
        """
        if direction == Direction.NORTH:
            return (x, y-1) if y>0 else None
        if direction == Direction.SOUTH:
            return (x, y+1) if y+1 < self.height else None
        if direction == Direction.EAST:
            return (x+1, y) if x+1 < self.width else None
        if direction == Direction.WEST:
            return (x-1, y) if x>0 else None

    def reverse_directions(self, x: int, y:int, directions:list[Direction]) -> list[tuple[tuple[int,int], Direction]]:
        # for coords (x,y) and directions from that coord, get a list of cords that those directions go to,
        # pointing back to the original coord ie:
        # (5,3) east => (6,3) west
        reversed_list = []
        for direction in directions:
            new_loc = self.get_direction_from_loc(x, y, direction)
            if new_loc:
                new_x, new_y = new_loc
                reversed_list.append(((new_x, new_y), direction.reverse()))
        return reversed_list

    def replace_trace(self, x: int, y:int, new_trace: Trace) -> None:
        self.board[y][x] = new_trace

    def calc_print_time(self):
        sum = 0
        for y in range(self.height):
            for x in range(self.width):
                position_factor = (1+ y + 1000*x)
                sum += self.get_trace(x, y).base_print_time() * position_factor
        return sum

    def __str__(self):
        """
            DAMAGED = '.'
    OBSTRUCTION = '#'
    VERT = '|'
    HORZ = '-'
    SW = '7'
    SE = 'F'
    NW = 'J'
    NE = 'L'
        """
        translation_map = {'|': '│', '-': '─', '7': '╮', 'F': '╭', 'J': '╯', 'L': '╰'}
        all_lines = []
        for line in self.board:
            current_line = ""
            for trace in line:
                current_line += translation_map.get(trace.value, trace.value)
            all_lines.append(current_line)
        return "\n".join(all_lines)


def repair_board(board: Board):
    pointed_at_by: map[tuple, set[Direction]] = defaultdict(set)
    blocked_by: map[tuple, set[Direction]] = defaultdict(set)


    # initial round, get the layout of the board...
    for y in range(board.height):
        for x in range(board.width):

            current_idx = (x, y)
            current_trace = board.get_trace(x, y)
            if current_trace == Trace.DAMAGED:
                # normally, we reference other nodes that WE are pointing to or blocking
                # so we are the value, not the key, but we handle the edges differently.
                # also, this only matters if the trace is damaged, because otherwise, we have a
                # trace here already.
                if y == 0:
                    blocked_by[current_idx].add(Direction.NORTH)
                elif y == board.height-1:
                    blocked_by[current_idx].add(Direction.SOUTH)
                if x == 0:
                    blocked_by[current_idx].add(Direction.WEST)
                elif x == board.width -1:
                    blocked_by[current_idx].add(Direction.EAST)
            else:
                # get blocked/point dirs
                block_dirs_for_trace = current_trace.blocks_dirs()
                reverse_blocked = board.reverse_directions(x, y, block_dirs_for_trace)
                add_to_map_if_damaged(board, reverse_blocked, blocked_by)
                pointed_dirs_for_trace = current_trace.points_dirs()
                reverse_pointed = board.reverse_directions(x, y, pointed_dirs_for_trace)
                add_to_map_if_damaged(board, reverse_pointed, pointed_at_by)

    # oof

    # okay!! we have some initial stuff. Now, we need to go through the pointed@/blocked sets and find
    # locs that have 2 in there.
    # then we:
    # 1. fill them in w/ the correct trace
    # 2. create new pointed@/blocked by created by that trace.
    while (max([len(l) for l in pointed_at_by.values()]) == 2) or (max([len(l) for l in blocked_by.values()]) == 2):
        pointed_at_by_filtered = {k: v for k, v in pointed_at_by.items() if len(v) == 2}
        for (x, y), dirs in pointed_at_by_filtered.items():
            # then we must be able to fill this in
            new_trace = Trace.from_dirs(*dirs)
            board.replace_trace(x, y, new_trace)
            # remove this from both blocked and pointed_at_by
            pointed_at_by.pop((x,y), None)
            blocked_by.pop((x,y), None)
            # this blocks directions...
            blocked_dirs = new_trace.blocks_dirs()
            reverse_blocked = board.reverse_directions(x, y, blocked_dirs)
            add_to_map_if_damaged(board, reverse_blocked, blocked_by)
        blocked_by_filtered = {k:v for k, v in blocked_by.items() if len(v) == 2}
        for (x, y), dirs in blocked_by_filtered.items():
            # then we must be able to fill this in
            leftover_dirs = {Direction.NORTH, Direction.SOUTH, Direction.EAST, Direction.WEST} - dirs
            new_trace = Trace.from_dirs(*leftover_dirs)
            board.replace_trace(x, y, new_trace)
            # remove this from both blocked and pointed_at_by
            pointed_at_by.pop((x,y), None)
            blocked_by.pop((x,y), None)
            # this points at directions...
            pointed_dirs = new_trace.points_dirs()
            reverse_pointed = board.reverse_directions(x, y, pointed_dirs)
            add_to_map_if_damaged(board, reverse_pointed, pointed_at_by)

    # this whole thing is very argh and I kind of hate it.
        

def add_to_map_if_damaged(board:Board, reversed_dirs: list[tuple[tuple[int,int], Direction]], map):
    for coord, dir in reversed_dirs:
        x, y = coord
        if board.get_trace(x, y) == Trace.DAMAGED:
            map[coord].add(dir)



def main():
    board = Board(BOARD)
    #print(board)
    #print('****************** DIVIDER *****')
    repair_board(board)
    print(board)
    print(board.calc_print_time())



if __name__ == "__main__":
    main()