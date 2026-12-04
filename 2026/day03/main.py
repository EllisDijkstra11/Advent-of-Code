import os
import timeit 
from pathlib import Path

def preprocess(input_lines: list[str]):
    map = {'#': True, '.': False}
    return [[map[char] for char in line] for line in input_lines.split('\n')]

def first(input):
    squares = 0
    for y in range(len(input)):
        for x in range(len(input[y])):
            if input[y][x]:
                for i in range(1, min(len(input[y][x:]), len(input[y:]))):
                    if input[y][x+i] and input[y+i][x] and input[y+i][x+i]:
                        squares += 1

    return squares

def second(input):
    squares = []
    for y in range(len(input)):
        for x in range(len(input[y])):
            if input[y][x]:
                for i in range(1, min(len(input[y][x:]), len(input[y:]))):
                    for tilt in range(i+1):
                        if y+i+tilt < len(input) and x-tilt >= 0 and input[y+tilt][x+i] and input[y+i][x-tilt] and input[y+i+tilt][x+i-tilt]:
                            square = [(x,y), (x+i, y+tilt), (x-tilt, y+i), (x+i-tilt,y+i+tilt)]
                            square.sort()
                            if square not in squares:
                                squares.append(square)

                        if x+i+tilt < len(input[y]) and y-tilt >= 0 and input[y-tilt][x+i] and input[y+i][x+tilt] and input[y+i-tilt][x+i+tilt]:
                            square = [(x,y), (x+i, y-tilt), (x+tilt, y+i), (x+i+tilt,y+i-tilt)]
                            square.sort()
                            if square not in squares:
                                squares.append(square)

    return len(squares)

if __name__ == "__main__":
    path = os.path.dirname(os.path.realpath(__file__))

    example = Path(path + '/example.txt').read_text()
    input = Path(path + '/input.txt').read_text()

    second_part = True
    debugging = False
    low = []
    high = []
    unknown = []
    
    def string_format(part, examples, input, prev_answers):
        for example in examples:
            print(f"{str('Part ' + part + ' - Example input').ljust(25)} {str('('+ str(example[0]) + ')').rjust(15)}: {example[1]}")

        if not debugging:
            low, high, unknown = prev_answers
            final_answer = input[0] is not None

            print(f"{str('Part ' + part + ' - Too low').ljust(41)}: {max(low)}") if low and not final_answer else False
            [print(f"{str('Part ' + part + ' - Wrong answer').ljust(41)}: {u}") for u in unknown] if unknown and not final_answer else False

            print(f"{str('Part ' + part + ' - Actual input').ljust(25)} {str('('+ str(input[0]) + ')').rjust(15)}: {input[1]}") if final_answer \
                else print(f"{str('Part ' + part + ' - Actual input').ljust(41)}: {input[1]}") 

            print(f"{str('Part ' + part + ' - Too high').ljust(41)}: {min(high)}") if high and not final_answer else False

    f_example = [[1, first(preprocess('#...#\n.....\n.....\n.....\n#...#'))], [1, first(preprocess('.#..#\n.....\n.....\n.#..#\n.....'))], [1, first(preprocess('.....\n.....\n.##..\n.##..\n.....'))], [1, first(preprocess('#.###\n.##.#\n##.##\n.#.#.\n.##.#'))], [2, first(preprocess('#..#\n.##.\n.##.\n#..#'))], [2, first(preprocess('#...#\n.....\n..#.#\n.....\n#.#.#'))], [2, first(preprocess('#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#'))], [2, first(preprocess('.##..\n.##.#\n.....\n#.##.\n..##.'))], [5, first(preprocess('#.#.#\n.....\n#.#.#\n.....\n#.#.#'))], [30, first(preprocess('#####\n#####\n#####\n#####\n#####'))]]
    f_input = [None, None]
    if not debugging:
        start = timeit.default_timer()
        f_input = [277, first(preprocess(input))]
        print(f"Time taken: {timeit.default_timer()-start}s")
    string_format(part='1', examples=f_example, input=f_input, prev_answers=[low, high, unknown])

    if second_part:
        print('\n')
        s_example = [[1, second(preprocess('#...#\n.....\n.....\n.....\n#...#'))], [1, second(preprocess('.#...\n....#\n.....\n#....\n...#.'))], [1, second(preprocess('..#..\n.....\n#...#\n.....\n..#..'))], [1, second(preprocess('....#..\n.......\n#......\n.......\n......#\n.......\n..#....'))], [6, second(preprocess('#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#'))], [6, second(preprocess('..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..'))], [5, second(preprocess('#.###\n.##.#\n##.##\n.#.#.\n.##.#'))]]#, [196, second(preprocess('#######\n#######\n#######\n#######\n#######\n#######\n#######'))]]
        s_input = [None, None]
        if not debugging:
            start = timeit.default_timer()
            s_input = [1103, second(preprocess(input))]
            print(f"Time taken: {timeit.default_timer()-start}s")
        string_format(part='2', examples=s_example, input=s_input, prev_answers=[low, high, unknown])
