from enum import Enum

from collections import defaultdict

from typing import Optional



SMALL_BOARD = """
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

BIG_BOARD = """
................#.7...7..#..#........-.....#..7.-.#....F....#.......#..7....F........#..#....#.....7........#..#....#..#..-.#..#....#....F.#
.L..J..||.JFJL..7..L.F.........|..7.-.J..|...F....7..JL.L...F.L.F.......J.|...|F.--........J...F.-.J|..F.L.......7......|........-.....|....
L....L...-.....F...-..#.F.L7.F.......-...JLJF....F.........7.-.-..J..#..-...|......F7...||..JL..--......#..||..L7....-.|..L..L7|.7..|F..L.F.
...7..7|..L7..7.....FJ.....J...|..7..-J..-.7....||..F.#F...J..F.....F..L.#...-...|............|.....|..|.J..|.........|..#....J.......-J...#
.|..7#|........7|.7...|F.L..L7..7#.....F..F.F.|...|..|...J..J|...|.#.-.7....#.J|..L.|.-.-.7.J|.|#F....7...|....F..|....F.......F..7F.....-..
|....-..-..L.|#......J|.#..J......J...J..L...#.|.|....|....-..F..|..F..L7..........-.#....L........-....#||........|..|.FJF..|.||..J.J#L7.7.
.L.L-.....#....J..L....L....|##..-.|.|..L.7.-.|..|.7....F..-.7....F........|L...F....-.L.....7..-7.7.-.#...7.L7.LJ.........F..||....7.-....J
.....#|F......7.-....J|.JF.....-....J.J..#.F....7.F...7F.....J..F..F.L..7LJ..J.....JL.....|....L..F....-..-...J....|.|..||#......J...|.JF.F.
...J....7#..J#....-....L7..|F.L.-..F.-....J....J.|.7.|.L.|.7F.....#........|......7..#F..|..-.JF..|F............L7.........F.F7...J.-..7.|..
..|..L7...-..-J|.-..7........F........7..|.J.L.FJ.7|..|.....|.#....F7....7..#..|......J...J..7..#L....7#|FJ...7F...-.F.-..J...|.||..--..|...
.......L.|.J..-.F..-..J.7....|.L.-.....#F........F......-.7..|.....JL.|.|.J|.JL..7..|L.J....#.J......|......-.|.#...J.#.--...|.........#.F.J
|..L..J.J.|..-.#.|L.7....7|....-...L.F......||.7|.#.7..F.#....|L7...........|.....|...7.-..#.-..|.|...|.-7||...L.................|..L.|.....
..-.-..L...........#..#.7..|L...7.|...F.#.J...|.|L.J|.....J..|...#|.--..7.JL..-..7...|.........F..|.L...-...|.JF7.7.....JF.|...L..F...J|.-.J
F.--.#..|.L.|.-J.....#.7..F...7.J..L.|.F.L.-......7...-.|.-...|....F.......---7..J....L....|.-..7|.....L.--7...|.J..#..|.....-..F...7#....-.
......F....-......#|..J....7...L..L.....|....-...-...F.|.#..L....-..F7...-.........L.-.........7..LJ..F.F..J...|...F.#|L...-...J..|.....7...
F.7..L.F.|..#F-.F.F..J..L...J...J..J|.||....#..|..-7.|..L....JL....L.LJ.L.----.F.-J...J.....F.#.J..F-J...-..|.7.|F.|........-.-.-....7F..J.7
...#..7...7......#.....F..|..-.L..-..J...|.F..7.F.#|..F7F.#.|..#.-.......7.7F...#...|..7..|..##.......|L.......L....|...L.--...7..F.J..F...|
#|...7...#..J.-J.F7.7.|L...L-.#.....-.||..L.|F........J..F.|.|..#.J.-7.7..J..-..7||......|..-...|....J...L-..L.F.J...|...#....J.......7..|..
..|...#|...|#.-.|....|....J...F.||.#.J.|L..7...F.L..J...F.|..|..F..-........#.JF......|||.F...L7.F..L.J.........F...FJ..J......F.....-.|..L.
.F...|...L...#.....7..7|..FJ...7..........|..#L.L.....F.......L7.7...7..7..|F...#....7L.....7............L-7..FJ||....JF.L.......-.-..#|....
..#...|.J#.7..L.L......|....|...|..|..|#.JL.#..#.7|F.-.....-.7..#.7.|..F.L...7..7F..7..-.7.-.L-.7F.|..7.7....|.....LJ..J....7.7.........|.7#
.L.F...L.##....L.|.F..J......|L7.....7.7.........|.L....|.-.7..7.7.........L..L...|...-.#.|..F.F.....J........L.F-...7..7|.|.J.J#.7#F.|.....
L.||F.L.L....7...|L..-7.F..L.....|.J....F....|.|..|..|.........||..|.7F-.|....F--.J......J.J.|..F..|..J.L7F.F-...F.-...7..JL..7..J...||...F.
.........J..#...F........F...JL...L....#..|.#...........7F..L....-..F...7...7FJ..#......-.F...||.7#..#.J...7......F.J.7..7...J.JF...J......#
.--..7LJ..J..JF.J#|.J|.J...J.F..|...#|L......L..F--.J||...|L-.....J|...|..F.|L.J....#.7....#F......J.........|.-J..-.7.....|......|..J|LJ...
.....J...7.7...#.........FJ...-7.||#...J||..JF-...7...|.||...J..L-..|.FJFJ........|..||.F7L..7|...7..J#.FJ.F..|..|..-.L-....L.7.....#.......
.F.F.F.L..|...L7L....|.||..|.7..............7....-..L.....|...7...J.......|..|..-...|.|....JF...FJ...7.J.-...J..L..-.#.7...J..L.-7#.7.7.....
..L.L.#......JF...-.L.L...J||..7......|...-..#.L-.#..FJ.||.#F7.|.-.-7|FJF...J.J......|..F.|#..L..##...J....-...|...-J....|L.J......J.#.F7|..
#..#....L...F..#.-...-..-.....-.L..|.7.J....F7.....7|.7|..L7..|.#.7........F....F..7|....F......L....-.|#....-.......J.....#..#F.7L..-...JF7
......L-..-..|..F.F.#..7...|....-.7.#.7.-.....FJ.7|.|F...|...|.L.......L-.7.#.-......J......||....L-J....F7L..LJF.F7F......7.L..FJ..F.......
...F....--..-.FJ...L.......|F.-.....-..L-..-J...7..L..FJ|..7....LJ.F.....#...|.J...|F.J..7.-...F-......FJ...#........L....F...J....F.#L...7.
.|.J.7.L.--.......|..#.........|L-.-..|.........J|L.............F.JL..F....F..|#.J|....7F....J||..|.J...#L...JL.-.-.7..#L..#|..JLJ..F..--7.J
|.#.....#....L.-7.J|##F-.F....|..7...|.L...7L.L-...7.L-.|..|.L...#..|..7F-7.#..7....|.7....J|........L......J..-..........-...7....#........
...JL.....L.-....F...F....#..#.L...L..|..|...F....-.|..F...........LJ...........F.|....|F.....F..J........L...#.-.-7F..||..-.....7F.|F.J....
..J.-........L.LJ........7..F.J.7|L....|L...|.|..|....|....|F.|..|.....F7L.|.7|#.7|.....|...7...J...7.-J.7.J.-..7.-.L.|..7..|L.-...L.|..F-.#
......F.LJ.........F7#F...J..-.J....L.J............L.F.|.||..|...L.|.7F..F..7.|.-..|.J.7...F..|L...7|...|...-..F.L..7..JF..L.....-..F.....L.
F.LJ......L...F-J.......J.....#..|.....7|..|LJL.#.....#...J#..|.....J.|...##...L.F.L..F.........J....|...F....-.F7.-.....#|...L...#.....7...
.......J|...L....|F..L....#.....7.-..--.|||....-..JL7...--...F...F...J...L7.J|.........F-.LJ|FJ|..|L...F-...-..........|F..L.....L..--.-..L7
.7.|.....--..J.7.......F.L.J.....F..-..#...F7....#....F.-..L7.F...#.7..#L...F..L..L..|..........J|L..|.....F.7.J#F.L-.7..L...-J.F-JF.7..#|..
..L..J.JF.....J.JF...|....7..|.7F.F..7..-7..|..F.........#.-....-..-.|#..|.|.F......|..#.F.F7FJ#........-........||.-.J.-.-...#...#.F..|F..7
...........L.F.7.....J|#.-.L.....#..#.--7..||...F..7F.F-....7.7...L.FJ..L...|..J|F.|....J......7......7....J....J...........J............F-J
..|..L..JF7...7..F....L..F..J.J.J....7....|..L...|......#L.......-....L...|.J.|.....|.7|....J...F.|.J..F7.J..L.|.J.|.#.7..L....|.-.F-..-7...
L-.F-.JF.......#F...7..F7..|..F-..-...|L-7...F.F...-......|...|.-.J.F...-......L.|.|.F....JF.L.7.F....L.....L.-.....|.J...F-.F..F....-..L-..
.....7..F..|.JL..7...........|....7..J.....JL.#.-..F....-..|.J.......7L..F...#F...L.L.#.J.....FJ..#L---.-.-...7#FJL..J.7L...-.L..7..-.7...-.
..|.|.J#.F.J...J#L..7.J|F..-..J.......JL.7...7.-..|.#..L....-..F.FJ|..F...|.7..F.........-J.7..F-......-7..-.|.......-JL...|........-7......
.J.|.F..........#..|.....F7....F--...F7.....J...7..J.....L7...|..L.....LJ..F.L......J..F...F....-....--..J..#..J..F.......L...L..-7..J.7#L.#
....|..L-.J.-.J...FJ#..#..L.||..#..-......7..7......JL.|#...#F.|.FJ#....FJL...JL7.L-..J..F..#.JF.-J.-..J.......7....7.--.|.7.J..............
#.7.J#.-...F..-..7....-..J....#...-..F...|...J...7..7...7.....F.|..7.......#.F......|..FJ..|.-.....-..-...-.7F....L.....#L..L-...J.J.F-.--.J
.7L..--.J.|.7.-J|.JL-..|#...-...L..-...L..L.L.L......|.7..-7.F.#..F.#.|...J..||L..-..#..##L.L..F..J..#.-.L....7.J..#..-....|....F..-J..#....
.......-................7......-.....JL.-..-..-..7L.L.#.F.-..|F....-....L7..F......FJ.7..#......F7....L.L.-....-..|.-..-.....#.-.F.......F.J
|.J.7L.7....|.J#.J.J..F7.--.-.---.--...-..--J......F.F-....F...|.7..J......7..|....J.J..|...J|F...J.7..J.-...|...7............J...#L..7L7...
...|......L-............7..F....F...7.7....-..L.L......7F.....7.F......F..7.7..F.J..J..7.L.-....F..J.7..J.-.....|.F..LJ#.7.F.L7..7......||..
.-..#.-.-.#.-..JF.|.|.F.....#..L.....|....-.7..L..7F.|.|....L..|...7|...7|.#....F....J.JL...JL.........F...7#.7.JL.L....#.J.L..L..JLJ......|
|......-.L.....-.#.|...7...L.7.....7#.LJ..-.....J#..#...7F.J.7||..|....7.....L.7.........F.-..L.-.-J.-J.-.J..J..-.#..L7......F..--..-.L.-..J
...FJ#....F.|.L.F.J...#...J.-..F.F...J....-.|.-....-.L......J....F.||.|.F...|...F...JF..||..-..-.-.....#....-.......L.|.J..#|.....7F...F.-..
LJ....J..J.|.....-7.F-..7.....L...F.-..F...#...-.|..J......7..F...#....|..|#..||..JL.......7..|....|FJ...-.#.7...J........#..F...-...-..F--J
...7.-..7.J|||........L..#F.J.F.F....|...J..--.--.......J...J#.F.L-.....||...7..F....-J|..F.|..L..7...7L--.....-...|..|L-7....F...-.L7.J....
.-.|.-.-..7..L.L.-.J...........L......-...7....-...J..F...L.F.|....J.7.7|.F-7L7F.L.F....L..-.#.....J.7....7.F.-.J||....F..|F...||F......--.J
F.....-..F.F......-.J...7F-JL.-....---..-7..-.-.#F..#..L.....|....-.F..|.L.#......7|..F..........#....7.7...|..#..|FJF..#.J.....J.--........
.-...-.7..#L.....L.-.J##..#.-.--.-.............J..F...7..F.F..7...-J....L...J....-...|.-..--.-.....-.....L.....7.......7...7.-...F...F..F-..
..J......|..-.-J.-.......|.....--..-..JF..7F.-..JF...F..|....-..7...-.|...L-..L-..7|..F.F.....-..J..#..7........-JL.|..L..J.....L..7||.....7
.......|..L.---.-...L..|..L.|F....-.J....J..7.--..#L..-....J.....F.|.7.|L...-..F7#..F..|..|F7...L..|..F..7..L..F...........|L--..#|.........
.-.-JL...J.....7.J...|...F....-....-...7F.J#....F.#..F..-.-..-J.....|....F.L.....-.-..JLJ.....#..F...L....7..7..#|.|F..7..JL...7.7.|F.-.7.7#
........F....J..L..7...F.....F..J.-..-J..F..J......|..|..-.-.......|.F..J|..7..7.....F7....7.7.7L.L...-....L..#.......7..J...J#.7......7....
F-...-.L.L.J...L.#F..J..L-.|FJ.-....-...#.F7.7....L..#..-.7...J.|.7.|L.....F..7....#......7...|..7.J...7.-.-JL..||..-..L-......7..--.J#.-...
|F..-.7.....LJ....J....F......-.-.J.--7.-...|...|......#..L..-..L-.L...--.....|.-...F7F--..-7....L...L7..-.F..F.......L..F..7F7L-.-....F..-7
|.F..#..L.#L..J.F7F.||..L.|.7F.-....F..-.....L...|L-...-.L..-..-...F7.....7|.7.|FJ.|||..FJ..L--.-.-.F..--...F...7..-..7#.........F.J|...F...
...7..F......-.L...#..F..-JF...-.-.-J...L.F7....F....7..-....7..-.J..#L..-..7.|.|.J..L...7..F....7...|F....7L.-7..L..|..7.-..JL...-........7
.7#.......J.J.....-.7#......#.7...7..L.|.-....J|.FJ.|.|....7|.JF.-..L......7...J.J.7...F.|....J.J.J.....F7......|L.-..|||...-......-..L.F..J
.....|.F...F.L7L.-.7..-.-........7.J..7....F......7..|...L...F.......||.#F...F......J#..|.|..F.....7..#L....-J.-....7.L..7...-....L.#....-..
|..L........L........L.....7L...#L...7..-.|...L.L-..7..7..7F7..|.#..L.....|F...7.--...#.....7.#L..7..7..-.-.F.#....|.|..-...-.F.L.-...#.F--.
L.-..L.7.-..#..F...JL.F..|..#L.....F..#.-...7L.--.#..L...7......L.J..#...7.L..-.....7.....-J..F....|..L7..F..L..|...L.....|F.....-.F..7....#
...#......#..#|...F-.L..J.J....--....-...J.J.--.-...L..-..LJLJ.-.-....7F..L.....F--..L.F.F.....F.7L..F.|....-.J.|..-.--......-......-7...|..
L....J|.J......7.7.7|......LJ.#.......J|.--....F....F-...L...........-..|....-....7.-...#.....7.#..7..|....JF.#|..|......7|L--..J.J.....#...
...7.7....F.7.#.|.7..|.J|.....-.F..7F.-....J....7L.....-.7..#|F.F.J.J..|.#.J..F..-.L7.L..7LJ.J...--..J...J......L...L.F.......J...7.7F...JL7
L.J...7.J..F..-..#.JL...J..#L7.7..|....7..L-J.7#...F....-..J...........||.........7.....||.-...J|..F.F--...7..F-...F.7L.J..|#..|F..F....|.-.
.-.7.......JF-.F..7......F.......L..7|#......7..J.....F.#F-.L7.....|.||...|..F.-7..L7|....|..|...J..L.#.-....|.7|...#....-7...L...7...7....7
..7..--.L-...#L.#|..-.....#|.F--...JL...-..J#..-.J..F..|....#.-.J.|....||..#..#..|...||.7L.|..J...-..F.L......F........L-...J.F.J..7.7L...7.
F-.....-..J.F.....|..7L..-........-...JF7.....F.F.F..||.|..F.F..7|...J............#F..J...7....-.-...||.-.-J...7|F.-..L-.L.F...F....#.....||
L7.7.-...F.J.-...F.....#..-..7.||F.-.|..L-.|........J....L..|.........|....J..--....|..J...J....-.-J........L........-....J..F..|..F.|.....J
..|....7........-...|F......-.....F...|.....L-J.-.-..--.-.-...7|.J.7...-J.-.....#..|..F...7#.7L..-.-.7L-....--.FJF.-.....#..|.......L..-....
L7...L7|#.J.JLJ..#....-.LJ.......F.F.7..F..---.....F...F...F....-....-......#FJ.....F..F.J.F...7F.#.....-.|.....7L-......-.L..J...7.7.....7.
..L.....-J.-.......F.-.-..-7L.....#.7.-..-....F7..J.F....7....L...JL7..J.-.7....L.-..|.|..L.F.7.....|F--.....7F..-.J....F.F...........L....|
...J|.7......|F.F7....F.|.....|L.-......7..F....JL.....F....F...JL...J....-.L7.--.F.-.|....-J#.--.|...--..7FJ..L-..7..L7....JL.-.-7..F.#LJ..
LJ...J..#.|...........J..-.#.|.....J#....|...F.-......7..-..JF.#..#...J............7.7.F......#..J..|#.-.....-....7.7...L.7........J......-7
....-.#F7..#.J#L..7L.....F-.L.#.7L-..JFJ...J.|..7F.|#..J..|L..L.....|#....|.7..L.##L.L...L......F..J....-.-JL...L7.....J....|.|.J...--.J....
..7..|...-7...#.-.....J......#.JL-.-..L.....|...J.-.....-...JL.|.|L.|..|.F.#......F.#..#...-7.L-...F-7F......7|....L.|..||........|L-.#...-7
.|....L-....F......-.-..F7.F........7........F..F..#...#..7..7...L...|....7.J.J.-J....|..7....#..-..FJ.#L7.7#..-7#..J.J|.....L7.......-....J
|...J...J....7.-....-.J...J.-.F.|....#..L...|..F.F...|...F.|..L.-..........|........J..L...-....F.....|......|....-.....|.|.....|..-JF.F....
..L...7.7.7.7.-..F.L...7F-...7.#.J..-.#L.-.#L....L-...FJ.|#..F.#..|..L..7.-...-...|......|#..L.F.#L.#..L....J...F7...-.|.....L.|.J.....L.J.J
F-...|.|...J.F..L....|.....|#..F-..F-J.-..-......F.-.|..JL7.|....L..J.-..F.F-...|...F.L-........F.....7..-.J#|.....|L.#.|.L.7...-.-..||.....
...-..L.|L..L.#.....-....L7|..7..7...-J....J...L7.7..|.-.....J.L-......|L......-..|.|.F.||.7.#..||L..J....#....L.L....7......L.....||...FJ..
F-..J..#..-..7.7F7...-J.#.....|.7....F...7..|....7...|L.#F....|..#L.......JL.|.......|..|.#..F.-....-.--....L-.......F.....L7.J|.....J.J...#
........7...J...||..7..|.J..F....F.L..-...||....#.7F..7.-.|.J.|.|...7...J......#..-.F....L.-..-..7.F..-...-.--J..J.|L.#.7.7.....-.|.....J.##
...|..#||..F.F7L...|...|L..F.....|L.7..F-....F.J..|.#F.F...#.....||F.F.|F.J|.-..-.-..#..|....F.....JF...----......J.--...#|.F..F.J..7.|..L.#
L.||.|...7..L.....7..JL.#F..-...L.....L...JF7...J..L....#F..J..|.........7..#.7L.-.F..J..|F.7.L.-J...7..#...--.-.-.--.J.L..J..L.F.|..|......
.-.....-..F...-.|F........|F.......L-..F.....7|...-.|||....|..#..-...F....|F....#...7.....|FJL.F......#F..L...............#...-....|||...|..
...JF....L.|L.......|.L.-..L.-.J#.....L...L.#..F.....J..|....#.....L-.|..7...|......J#F..L....L.F.-.F...|...J.7F.F..|..FJF...-....L.L.....L.
#.J.......7.-.7F...F..-.....-...-.-J#......#..#|..7.-.F-...7L7.|..|......|.|.........F.||..J|.7#.-...7LJ.--7.JL...F-..J...LJ.........#.J.J..
#..L..F..|.7.....7F.F...F..-.-.-.-..#F.L.-...L...-J|....7||.-.|.|...-..|.....|.L................-.|.-...-......7.7|.-...7....7F7.JLJ....J..#
....#F..-.#..|F....-.LJ..LJ.....#..L7.L....J..JL....L.7F.....#............L.|...L-.7|F.L.F..|.7L.|.....F.F.L.-.L...L.-.#..|.7...F...--.|.J##
....-.F....-..|F.|..#...#..L--..-....|....L..#....#.....#|....L.....#F..-..7|..J......7.-..J.F....F.....L...F....-.-.-J..#...|...7|...7....#
L....7....7..7..7L..7..|......L-...J#...7F7....L.....L7L..LJF...F.L.7..#.7#.......L.|#.L.-....7L.|...7.7....|L--.......JL.7.J...F...7...F...
....-...F.........F..-..L...J........||.......L7|......F.|.........-.|.....|.|..||....J...J....#..|..|#L............J.7......|......|.7.....
...F.F.F..J..-..#L.....|.....--.7.......||.||.....||..||#|...L..|...#..L-.....|#....F-.......|F.|....|..#.7.7|....L..J.|#..|...L-J.......7F.
F.L...#L-..J#.....---...J.-....#.J#..|.J......L.|.......7...|.....|..|..F.|||...||....7.J|..|..|..||..|..J....-....||.J..J....#..#.J.J#L-..|
|L...7#..F-.....F-.--.-....7LJ.....-.L..J..||..7..|.F.|#.|.|...J|..FJ..|...........7.|...J..|F..|....|.L....|...L....|..F.7.......#...#...J.
L...7......---.-..-...-J|...F..F..7.....F.||...||.....L.|....|L7.L.|.....JF.J..|||..|L.....L...7.|L7..L.7L.|..F..-..7.||.7....-....J....F7..
.....LJF.7.#.7..#L.-.....|.7.F...|..|.7..#...|...|..#L.|..|.|....-7..L.#........|..FJ..||....J|.|............-..-....|..7..#.-..7#L.L.J....#
.L.-....#L.F.....-....J|#L..J..|L..|.7..L..-....|.--.........J......-.F..F7...|.....7.|.||.F-..|.#.|#..|.-.7F..L.-.-.....7..L.F-...J..7..--.
.......J..7.--7.-.|.-...7........#.J#.|..|.....#|...J...|..F-..J..#.....7...#|....|..|.|......-...J..7#|..7..#L-.....L.J#..J....7....#L.-...
#..F.7...7.#.......-.......7..F............J|F.F.|...7.......7..7.-..--....-...JL-..7.L.LJ.J...FJL..F....-.#..--.........|.F...7...|#......#
....7.........-7L.7...7|#.7..F.|F.F.L...L.F...#|..#....|L...|..F.F....FJL.7..L....-..L....#..-........L..-...F.7.7..|..F...|F.#..7...JL..7..
.-.#L..F..7.-......|.|.....#..7..|.-...L.#..7L...F.J.....#.F..|...|....-...L-.#.-7....-.F..JF..F..J|......F.7........L..F.#....-..J.J..F..J.
F.....J...|.7..F.-.....J...-...||...-.L.|.-..FJ.|.-.........#.J#|..7.|..F.|.........|#...#L.....7....#.7...#.FJF.F..F.-....L.F...F.....J|.-J
...L--.....F.......|F...-.F.7.7....F..-..L.F...|...J.....JF..--.....|....#LJ..7.L.......J..J||....-...7|.|....-...|..-.-.FJ.......F.|....|..
|.......J.......J.7....F..|F...|..7.7F.FJ....FJ..L7...J..#..7..F7..|..L.F...J.|..||.|.......J........F......F....J......7..|..-J.....|F.L..|
....7.||...|...|...|F...F...7.#....#...J#..|...||........--......|#.J....F.L...F.....#...7.|F.|..|......|.|..L.|F..-..J#.-...7..||#....-....
..L.....L.7.7.J...J....|.....|.JL...JL...F....|..|F7.F.|.-.-...|.....-.F7..--.|.#.J.J..J...|.7.-7.7....|..L.-.....L.....-.-.F........-..-.|.
...-7.#..#...#..|L.|F.....7.-.|...|F..-...-.#...J.....F.F7.-.|||..F.|....F.....L.#......|...#.F..#L.|...|.F-...||.7..F7F...7.7..7.7FJ.7..#..
.-........J......#|.....|..#.....#..|..-.7....L.....|..#.....|.....#...||...J#..........|..|F..#...-..J||....L...#.......J#.7.J.|.........||
...7.7F..F.F.|#L...|..|#..F...F...-..F..7...F..7..L-.#..|F....-7.7......L7....#.7L7.|....F....L-.|L...F..|..|.J...-.L.--...7.7...|..7....L..
F.|....7..|.....FJF..7L.....-..|.-.|..L.....|.|.|.-....L..F.J...F..J..LJ..L..J........F.|.......7|...|.7...FJL.7#L-..F...-..7...|L...JL....|
...#.J...J..L.|..-.F..FJ..|F....L....L..|.J....|....F.7..........7..7..-.F....J.L..7...|.#.....J.|..F.F..-...F...-.F..#.L...........F....|..
.|.....#..-..7....#....7.JL..|.J...J.F7...F.|F-.|..|....|.||.J.J#..-..F-7....F.............|F...J..|.#L7F...|.|.-.|..L....F...L..-.-..7.|...
.|.F.L......7...J.---..J#.......L-...J.|.J|....F.L..7...J|.......|..7....7.7|.|F.F.|..#LJ|........J.....||...J.J#......|.7..7F..-....|..||..
....L7FJ..J|.7...7....L....7.J#....J..L.#....F..#..#|..|....L..JL.F-....#....J...JL..J.....7....|..F.L....L.-...7.J...7.-.L...|..7..L.|..|..
|.7#........#L..|...J....L.....FJL-...--.....L7.FJL...#..7.|..F.....FJ|.-J..#.J.-.....JF.FJ..#..||....F.||...7F7.-.....-.....|.F..|....|..LJ
..|...7..L........F.--J...........7F.F..JFJ.-......F.L..F....F.|..7.......FJ...7..FJ.-7....#..-...L.FJ.7.......|F....JF..7F.|....|.-..L.|...
#L.....7..#.-.LJ.......L.|..L..J.#..........F.F..F.|L.|..-7...#.L.....|.-...L7|..L......|...J..F.F.7..7.|..|L.7...F7...L...#.J..|..-7..#....
...J....7..F-J....J..J..7....J..J.JL.#..L....7....F.....7....|....LJ.7.L....#.....#..-.....J..|...7.7F........JL.L....L..--...L......J...J|#
L.7.7..#.-J..7.....|F..|.|..J.-..J...-.#..|......F.#L.....F...L7......|.-.L..J.|....-..|||L.|#.J...#.L.-...|....|..7.|..-..F....-.#...7|....
.....L......-.|......7F......L........L..7.7.7L..|F....J.|..7|..F.J|..J..........F...7F....|.....L7.J....|.......|#.|....FJ.............#...
.L.|.F.L..7..7..|..L...7.|.....L.|L.7.F.#.F.#L.||..7F....|||..L..#......J.|..L.7#......F...|.|.7..|..L.|..|.L7..|..........L.|....7.--.-...#
.7....F.-.J..|.|..J..|F.L..J..F........#.J...-.|..#L..|.....|...L....|.-.......L.F..L.....F...|....#.....|.....J.7L7##|L-.......L....7..|...
F..-...7....J....|.J#.L7.-...F...7.L7.L...|.7....|..-....||.L..F.L7...#..|...|.-J..J...||..F..|L..J...#L...|.-..7........J....|F.#..#L....-.
......#.|..L.7.--....|....-...#.7......J.J..J..|..|F.7|................|..|F7....#.7.7|.....#.....7.....#||.F...J#..JL7|...7.7.....#.7..-...
..J.7...J.7.-.....F....#....L....|.L..|.JF.L.|..|..|....|..#L...7.|#.FJ......7......#...|.-....-...#..-......#....L.#...J...#....7....J.....
......L....|..---..||.-.J.7...7.|.|..||.....J|.-.|........J........7.....L.-..F.F.....|..|......J..-.-....L-.7..7..F.......-..|.|..7...L.-J.
#....-....L........L................#....#..........#..#..#.....#......#....J......#.......#..#.........#...-..........#....J........#......
"""

"""
notes though processes on part 2
we need 1 continuous line. 
so, we can trace the line, starting in one spot, moving on fixed lines
when we reach a spot that isn't filled in yet, we can (tentatively)
pick a trace that isn't immediately invalid. 
a trace is not immediatly invalid iff:
1. it doesn't connect invalidly (that is, it doesn't point to somewhere that is blocked, ie: |7)
   or the reverse, it doesn't block somewhere that is pointed to
... actually, I think that is good enough? it sort of depends on our approach...

but then, we can fill in blocked/pointed
and fill in anything that now has a required trace, and repeat that till we:
1. have no more required traces
2. we hit a contradiction (something has 3 pointed at or 3 blocked)

then we continue with the line tracing.
we may find that we hit a previously followed circut but have not filled in the whole board
(that is, we have created a loop that does not cover the whole board)

either a contradition or creating a sub-loop means that a decision we have made is invalid, and
we need to retrace our steps/reset choices, and pick a different choice.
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
        translation_map = {'|': '│', '-': '─', '7': '╮', 'F': '╭', 'J': '╯', 'L': '╰'}
        all_lines = []
        for line in self.board:
            current_line = ""
            for trace in line:
                current_line += translation_map.get(trace.value, trace.value)
            all_lines.append(current_line)
        return "\n".join(all_lines)

class Board_Repairer():
    def __init__(self, board: Board):
        self.board = board
        self._setup()

    def _setup(self):
        self.pointed_at_by: map[tuple, set[Direction]] = defaultdict(set)
        self.blocked_by: map[tuple, set[Direction]] = defaultdict(set)
        self.obstruction_count = 0
        for y in range(self.board.height):
            for x in range(self.board.width):
                current_idx = (x, y)
                current_trace = self.board.get_trace(x, y)
                if current_trace == Trace.OBSTRUCTION:
                    self.obstruction_count += 1
                if current_trace == Trace.DAMAGED:
                    # normally, we reference other nodes that WE are pointing to or blocking
                    # so we are the value, not the key, but we handle the edges differently.
                    # also, this only matters if the trace is damaged, because otherwise, we have a
                    # trace here already.
                    if y == 0:
                        self.blocked_by[current_idx].add(Direction.NORTH)
                    elif y == self.board.height-1:
                        self.blocked_by[current_idx].add(Direction.SOUTH)
                    if x == 0:
                        self.blocked_by[current_idx].add(Direction.WEST)
                    elif x == self.board.width -1:
                        self.blocked_by[current_idx].add(Direction.EAST)
                else:
                    # get blocked/point dirs
                    block_dirs_for_trace = current_trace.blocks_dirs()
                    reverse_blocked = self.board.reverse_directions(x, y, block_dirs_for_trace)
                    self._add_to_map_if_damaged(reverse_blocked, self.blocked_by)
                    pointed_dirs_for_trace = current_trace.points_dirs()
                    reverse_pointed = self.board.reverse_directions(x, y, pointed_dirs_for_trace)
                    self._add_to_map_if_damaged(reverse_pointed, self.pointed_at_by)

    def _can_progress_strict_board_repair(self):
        if self.pointed_at_by or self.blocked_by:
            for value in list(self.pointed_at_by.values()) + list(self.blocked_by.values()):
                if len(value) >= 2:
                    return True
        return False
            

    def strict_board_repair(self) -> Optional[list[tuple[int, int]]]:
        """
        only modify those traces that can be evaluated by looking at adjacent traces only
        modify the board
        and return all changed traces
        if we hit a contradiction, reset what we have done and return None
        """
        changed_traces = []

        while (self._can_progress_strict_board_repair()):
            
            contradition = self._contradiction()
            if contradition:
                self._reset_traces(changed_traces)
                return None
            
            pointed_at_by_filtered = {k: v for k, v in self.pointed_at_by.items() if len(v) == 2}
            for (x, y), dirs in pointed_at_by_filtered.items():
                # then we must be able to fill this in
                new_trace = Trace.from_dirs(*dirs)
                self._set_trace(x, y, new_trace)
                changed_traces.append((x,y))
            blocked_by_filtered = {k:v for k, v in self.blocked_by.items() if len(v) == 2}
            for (x, y), dirs in blocked_by_filtered.items():
                # then we must be able to fill this in
                leftover_dirs = {Direction.NORTH, Direction.SOUTH, Direction.EAST, Direction.WEST} - dirs
                new_trace = Trace.from_dirs(*leftover_dirs)
                self._set_trace(x, y, new_trace)
                changed_traces.append((x,y))

        return changed_traces

    def _single_step_contradiction_coords(self):
        single_pointed_at = [k for k, v in self.pointed_at_by.items() if len(v) == 1]
        res = []
        for x,y in single_pointed_at:
            if len(self.blocked_by[(x,y)]) == 1:
                res.append((x,y))
        return res



    def single_step_contradiction_fill(self, path) -> list[tuple[int, int]]:
        """
        for everything that has 2 possibilities, if either one has an immediate contradiction, 
        we can fill it in with the other.
        """
        for x,y in self._single_step_contradiction_coords():
            valid_traces = self._all_valid_traces(x, y)
            failure_count = 0
            last_success: Trace = None
            for valid_trace in valid_traces:
                self._set_trace(x, y, valid_trace)
                changed_locs = self.strict_board_repair()
                if changed_locs == None:
                    failure_count += 1
                else:
                    # is loops too expensive to calculate??
                    # this should be cheap-o... we could even make this cheap-o-er.
                    # and just check if we added a 3rd entry to pointed_at/blocked by?
                    last_success = valid_trace
                # reset for the next loop
                all_changed_locs = [(x, y)] + (changed_locs or [])
                self._reset_traces(all_changed_locs)
            if failure_count == len(valid_traces) -1:
                # only 1 thing worked!
                print(f"setting ({x},{y}) to {last_success} due to single step contradiction")
                self._set_trace(x, y, last_success)


    def _set_trace(self, x:int, y:int, trace: Trace):
        """
        set loc (x,y) as given trace and update pointed_at_by and blocked_by
        """
        self.board.replace_trace(x, y, trace)
        self.pointed_at_by.pop((x, y), None)
        self.blocked_by.pop((x, y), None)
        # update pointed_at_by
        pointed_dirs = trace.points_dirs()
        reverse_pointed = self.board.reverse_directions(x, y, pointed_dirs)
        self._add_to_map_if_damaged(reverse_pointed, self.pointed_at_by)
        # udpate blocked_by
        blocked_dirs = trace.blocks_dirs()
        reverse_blocked = self.board.reverse_directions(x, y, blocked_dirs)
        self._add_to_map_if_damaged(reverse_blocked, self.blocked_by)

    def _reset_trace(self, x:int, y:int):
        """
        set loc (x, y) to Trace.DAMAGED and remove pointed_at_by and blocked by this loc
        AND update pointed_at_by and blocked by FOR this loc.
        """
        self.board.replace_trace(x, y, Trace.DAMAGED)
        for direction in {Direction.NORTH, Direction.SOUTH, Direction.EAST, Direction.WEST}:
            other_loc = self.board.get_direction_from_loc(x, y, direction)
            if other_loc:
                other_x, other_y = other_loc
                # this location is now neither blocked by or pointed at by the opposite direction.
                trace_at_other = self.board.get_trace(other_x, other_y)
                direction_rev = direction.reverse()
                if trace_at_other == Trace.DAMAGED:
                    self.pointed_at_by[(other_x, other_y)].difference_update({direction_rev})
                    self.blocked_by[(other_x, other_y)].difference_update({direction_rev})
                # does this other location block or point at x, y?
                if direction_rev in trace_at_other.points_dirs():
                    self.pointed_at_by[(x, y)].add(direction)
                elif direction_rev in trace_at_other.blocks_dirs():
                    self.blocked_by[(x, y)].add(direction)
            else: 
                # if other_loc doesn't exist, it must be an edge. So current loc x,y must be blocked by it
                self.blocked_by[(x, y)].add(direction)

    def _add_to_map_if_damaged(self, reversed_dirs: list[tuple[tuple[int,int], Direction]], map):
        for coord, dir in reversed_dirs:
            x, y = coord
            if self.board.get_trace(x, y) == Trace.DAMAGED:
                map[coord].add(dir)

    def _contradiction(self) -> bool:
        """
        return true if we have found a contradiction, false otherwise
        """
        return bool(
            {k: v for k, v in self.pointed_at_by.items() if len(v) > 2} or 
            {k: v for k, v in self.blocked_by.items() if len(v) > 2})

    def _reset_traces(self, changed_traces: list[tuple[int, int]]):
        print (f"resetting {len(changed_traces)} traces...")
        for x, y in changed_traces:
            self._reset_trace(x, y)

    def _get_starting_coords(self) -> tuple[int, int]:
        for y in range(self.board.height):
            for x in range (self.board.width):
                if self.board.get_trace(x, y) not in {Trace.DAMAGED, Trace.OBSTRUCTION}:
                    return (x, y)

    def full_board_repair(self):
        # first, do strict board repair. 
        # We don't care about the changed traces result here because these have no chance of changing
        self.strict_board_repair()
        self.single_step_contradiction_fill()
        print(self.board)
        # yay! now we need to find a trace all through the circut. 
        # We should start at something that already has a non block/damaged trace in it.
        # lets just start in the upper left corner-ish, because, why not
        start_x, start_y = self._get_starting_coords()
        # we have our start! lets keep track of our path

        current_x, current_y = start_x, start_y
        path = [(current_x, current_y)]

        print("OMG DONE WITH SINGLE STEP CONTRADICTION FILL!!!")
        # and pick a direction we have "come from"
        prev_direction = self.board.get_trace(current_x, current_y).points_dirs()[0].reverse()

        self._follow_traces(current_x, current_y, prev_direction, path)
        

    def _guess_trace(
            self,
            current_x:int, 
            current_y:int, 
            prev_direction: Direction, 
            path: list[tuple[int, int]]
            ) -> bool:
        valid_traces = self._all_valid_traces(current_x, current_y)
        for valid_trace in valid_traces:
            print(f'made a guess of {valid_trace} @ ({current_x}, {current_y})')
            self._set_trace(current_x, current_y, valid_trace)
            changed_locs = self.strict_board_repair()
            if changed_locs != None:
                if not(self._has_isolated_loop(changed_locs, path)):
                    if self._follow_traces(current_x, current_y, prev_direction, path):
                        return True
            # if we are here, it didn't work...
            # reset for the next loop
            all_changed_locs = [(current_x, current_y)] + (changed_locs or [])
            self._reset_traces(all_changed_locs)
        return False

    def _follow_traces(
            self,
            current_x: int, 
            current_y:int, 
            prev_direction: Direction, 
            path: list[tuple[int, int]]
            )-> bool:
        while not self.board.get_trace(current_x, current_y) == Trace.DAMAGED:
            start_x, start_y = path[0]
            # continue along our path...
            current_trace = self.board.get_trace(current_x, current_y)
            current_direction = self._get_next_direction(current_trace, prev_direction)
            current_x, current_y = self.board.get_direction_from_loc(current_x, current_y, current_direction)
            if (current_x, current_y) == (start_x, start_y):
                # we made our way back to the begining... but is our path as long as it should be?
                if len(path) == self.board.width * self.board.height - self.obstruction_count:
                    # yay!
                    return True
                else:
                    # if not, we must have made an invalid choice.
                    print(f"made our way back to start, but it's not right... (current path length is {len(path)}, goal: {self.board.width * self.board.height - self.obstruction_count})")
                    #print(self.board)
                    return False
            path = path + [(current_x, current_y)]
            prev_direction = current_direction
        # we've gotten to the end of our current line tracing (and the current trace is damaged)
        return self._guess_trace(current_x, current_y, prev_direction, path) 

    def _has_isolated_loop(self, changed_locs, path):
        # every changed_loc should either:
        # 1. be able to be followed to a damaged node (not a loop!)
        # 2. be able to be followed to the start or end of our path

        for x, y in changed_locs:
            if self._loops(x, y, [path[0], path[-1]]):
                print("has an isolated loop!")
                return True
        return False

    def _get_next_direction(self, current_trace:Trace, prev_direction:Direction) -> Direction:
        curr_loc_points_at = current_trace.points_dirs()
        # one of these we have come from, so pick the other
        current_direction = [loc for loc in  curr_loc_points_at if loc != prev_direction.reverse()][0]
        return current_direction


    def _loops(self, current_x:int, current_y:int, ends:list[tuple[int, int]]) -> bool:
        # it 100% does not matter what direction we go in. so pick one!
        dir = self.board.get_trace(current_x, current_y).points_dirs()[0]
        x, y = current_x, current_y
        while True: #sigh. I so do wish I had a do while sometimes
            # go direction
            x, y = self.board.get_direction_from_loc(x, y, dir)
            current_trace = self.board.get_trace(x,y)
            if self.board.get_trace(x, y) == Trace.DAMAGED:
                return False
            elif (x, y) == (current_x, current_y):
                return True
            elif (x, y) == ends[0] or (x, y) == ends[1]:
                return False
            else:
                dir = self._get_next_direction(current_trace, dir)
                




    




    def _all_valid_traces(self, x:int, y: int) -> list[Trace]:
        """
        this location MUST have exactly one location pointing to it!
        return all possible valid traces given that this location is blocked pointed at by a certain directions,
        and MAYBE blocked by a certain direction.
        """
        pointed_at_by = self.pointed_at_by[(x, y)]
        blocked_by = self.blocked_by[(x, y)]
        required_dir = next(iter(pointed_at_by))
        remaining_dirs = {Direction.NORTH, Direction.SOUTH, Direction.WEST, Direction.EAST} - pointed_at_by - blocked_by

        valid_traces= [Trace.from_dirs(required_dir, remaining_dir) for remaining_dir in remaining_dirs]
        return valid_traces



def main():
    board = Board(BIG_BOARD)
    #print(board)
    #print('****************** DIVIDER *****')
    board_repairer = Board_Repairer(board)
    board_repairer.full_board_repair()
    #board_repairer = Board_Repairer(board)
    #board_repairer.strict_board_repair()
    #print(board)
    print(board.calc_print_time())



if __name__ == "__main__":
    main()