import os
import math
import timeit 
from pathlib import Path
from collections import defaultdict

def preprocess(input_lines: list[int]):
    return [[lights.split(',') for lights in line.split('-')] for line in input_lines.split('\n')]

def first(input):
    IDs = list(set([light for lights in [lights for line in input for lights in line] for light in lights]))
    IDs.sort()

    lights = defaultdict(set)
    for ID in IDs:
        for i, j in input:
            if i[0] == ID:
                lights[ID] |= set(j)
            elif ID in j:
                lights[ID].add(i[0])

    unvisited = set([i for i,j in lights.items() if len(j) == 4])
    found = [i for i,j in lights.items() if len(j) == 3]

    while len(unvisited) > 1:
        new_found = set()
        for ID in found:
            new_found |= lights[ID]

        new_found &= unvisited
        unvisited -= new_found
        found = list(new_found)

    return list(unvisited)[0]

def second(input):
    coordinates = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}
    target = '2026'
    IDs = list(set([light for lights in [lights for line in input for lights in line] for light in lights]))
    IDs.sort()

    lights = defaultdict(set)
    for ID in IDs:
        for i, j in input:
            if i[0] == ID:
                lights[ID] |= set(j)
            elif ID in j:
                lights[ID].add(i[0])

    size = int(math.sqrt(len(IDs)))
    field = [[0 for _ in range(size)] for _ in range(size)]
    
    visited = []
    unvisited = [i for i,j in lights.items() if len(j) == 4]
    corners = [i for i,j in lights.items() if len(j) == 2]
    found = [corners[0]]

    while len(found) > 0:
        ID = found.pop(0)
        visited.append(ID)
        neighbors = set(lights[ID]) - set(unvisited) - set(visited)

        if len(neighbors) > 1:
            neighbors.pop()

        found += list(neighbors)

    for i in range(size):
        field[0][i] = visited.pop(0)
    for i in range(1, size):
        field[i][size - 1] = visited.pop(0)
    for i in range(1, size):
        field[size - 1][size - i - 1] = visited.pop(0)
    for i in range(1, size - 1):
        field[size - i - 1][0] = visited.pop(0)

    for y in range(size):
        for x in range(size):
            if field[y][x] == 0:
                neighbors = set([field[y+1][x], field[y][x+1], field[y-1][x], field[y][x-1]]) - set([0])
                for ID in unvisited:
                    if neighbors <= lights[ID]:
                        field[y][x] = ID
                        unvisited.remove(ID)

    location = {field[y][x]: (x, y) for x in range(size) for y in range(size) if field[y][x] in ['1', '2', '3', target]}

    x_difference = location[target][0] - location['1'][0]
    y_difference = location[target][1] - location['1'][1]
    if coordinates['1'][0] - coordinates['3'][0] == location['1'][0] - location['3'][0]:
        return f"{coordinates['1'][0] + x_difference},{coordinates['1'][1] + y_difference}"
    
    return f"{coordinates['1'][0] + y_difference},{coordinates['1'][1] + x_difference}"

if __name__ == "__main__":
    path = os.path.dirname(os.path.realpath(__file__))

    example = Path(path + '/example.txt').read_text()
    input = Path(path + '/input.txt').read_text()

    second_part = True
    debugging = True 
    debugging = False
    low = []
    high = []
    unknown = []

    def string_format(part, example, input, prev_answers):
        print(f"{str('Part ' + part + ' - Example input').ljust(25)} {str('('+ str(example[0]) + ')').rjust(15)}: {example[1]}")

        if not debugging:
            low, high, unknown = prev_answers
            final_answer = input[0] is not None

            print(f"{str('Part ' + part + ' - Too low').ljust(41)}: {max(low)}") if low and not final_answer else False
            [print(f"{str('Part ' + part + ' - Wrong answer').ljust(41)}: {u}") for u in unknown] if unknown and not final_answer else False

            print(f"{str('Part ' + part + ' - Actual input').ljust(25)} {str('('+ str(input[0]) + ')').rjust(15)}: {input[1]}") if final_answer \
                else print(f"{str('Part ' + part + ' - Actual input').ljust(41)}: {input[1]}") 

            print(f"{str('Part ' + part + ' - Too high').ljust(41)}: {min(high)}") if high and not final_answer else False
            print("\n")

    f_example = [6, first(preprocess(example))]
    f_input = [None, None]
    if not debugging:
        start = timeit.default_timer()
        f_input = [680, first(preprocess(input))]
        print(f"Time taken: {timeit.default_timer()-start}s")
    string_format(part='1', example=f_example, input=f_input, prev_answers=[low, high, unknown])

    if second_part:
        s_example = [None, second(preprocess(example))]
        s_input = [None, None]
        if not debugging:
            start = timeit.default_timer()
            s_input = ['31,49', second(preprocess(input))]
            print(f"Time taken: {timeit.default_timer()-start}s")
        string_format(part='2', example=s_example, input=s_input, prev_answers=[low, high, unknown])
