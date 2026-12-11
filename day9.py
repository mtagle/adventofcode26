from enum import Enum

from collections import defaultdict

from typing import Optional


BOARD = """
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
        if new_trace == Trace.HORZ:
            n = 6
        self.board[y][x] = new_trace

    def calc_print_time(self):
        sum = 0
        for y in range(self.height):
            for x in range(self.width):
                position_factor = (1+ y + 1000*x)
                sum += self.get_trace(x, y).base_print_time() * position_factor
        return sum

    def __str__(self):
        all_lines = []
        for line in self.board:
            current_line = ""
            for trace in line:
                current_line += trace.value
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
    #print(board)
    print(board.calc_print_time())



if __name__ == "__main__":
    main()