import os
import re
import timeit
from pathlib import Path

def preprocess(input_lines: list[int]):
    found = {}
    distance = []
    between = []

    fakes = []
    input = input_lines.split('\n')
    for line in input:
        if re.search(r'is .0,.0 from', line):
            input_lines = input_lines.replace(f'{line}\n', '')
            input_lines = re.sub(f'{line[0]}', f'{line[-1]}', input_lines)

    for line in input_lines.split('\n'):
        if 'at' in line:
            ID, location = tuple(line.split(' is at '))
            coordinates = tuple(map(int, location.split(',')))
            found[ID] = coordinates
        elif 'between' in line:
            ID, neighbors = tuple(line.split(' is between '))
            first, second = neighbors.split(' and ')
            between.append([ID, [first, second]])
        else:
            ID, location = tuple(line.split(' is '))
            location, reference = tuple(location.split(' from '))
            coordinates = location.split(',')
            distance.append([ID, [int(coordinates[0]), int(coordinates[1])], reference])
            
    return [found, distance, between]

def first(input):
    found, distance, between = input

    while 'SHOVEL' not in found:
        not_found = []
        for location in distance:
            if location[-1] in found:
                pos_x, pos_y = found[location[-1]]
                dist_x, dist_y = location[1]
                found[location[0]] = [pos_x + dist_x, pos_y + dist_y]
            else:
                not_found.append(location)
        distance = not_found

        not_found = []
        for location in between:
            if location[1][0] in found and location[1][1] in found:
                first_pos = found[location[1][0]]
                second_pos = found[location[1][1]]
                pos_x = (first_pos[0] + second_pos[0])//2
                pos_y = (first_pos[1] + second_pos[1])//2
                found[location[0]] = [pos_x, pos_y]
            else:
                not_found.append(location)
        between = not_found

    return f'{found['SHOVEL'][0]},{found['SHOVEL'][1]}'

def second(input):
    found, distance, between = input
    while 'X' not in found:
        # print(len(distance), len(between))
        # print(distance[:3], between[:3], 'CB' in found, 'SGQMS' in found)
        not_found = []
        for location in distance:
            if location[-1] in found:
                print('distance 1')
                pos_x, pos_y = found[location[-1]]
                dist_x, dist_y = location[1]
                found[location[0]] = [pos_x + dist_x, pos_y + dist_y]
            elif location[0] in found:
                print('distance 2')
                pos_x, pos_y = found[location[0]]
                dist_x, dist_y = location[1]
                found[location[-1]] = [pos_x - dist_x, pos_y - dist_y]
            else:
                not_found.append(location)
        distance = not_found

        not_found = []
        for location in between:
            if location[1][0] in found and location[1][1] in found:
                print('between 1')
                first_pos = found[location[1][0]]
                second_pos = found[location[1][1]]
                pos_x = (first_pos[0] + second_pos[0])//2
                pos_y = (first_pos[1] + second_pos[1])//2
                found[location[0]] = [pos_x, pos_y]
            elif location[0] in found and location[1][0] in found:
                print('between 2')
                first_pos = found[location[0]]
                second_pos = found[location[1][0]]
                pos_x = first_pos[0] + (first_pos[0] - second_pos[0])
                pos_y = first_pos[1] + (first_pos[1] - second_pos[1])
                found[location[1][1]] = [pos_x, pos_y]
            elif location[0] in found and location[1][1] in found:
                print('between 3')
                first_pos = found[location[0]]
                second_pos = found[location[1][1]]
                pos_x = first_pos[0] + (first_pos[0] - second_pos[0])
                pos_y = first_pos[1] + (first_pos[1] - second_pos[1])
                found[location[1][0]] = [pos_x, pos_y]
            else:
                not_found.append(location)
        between = not_found

    return f'{found['X'][0]},{found['X'][1]}'
    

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

    f_example = ['10185,13797', first(preprocess(example))]
    f_input = [None, None]
    if not debugging:
        start = timeit.default_timer()
        f_input = [None, first(preprocess(input))]
        print(f"Time taken: {timeit.default_timer()-start}s")
    string_format(part='1', example=f_example, input=f_input, prev_answers=[low, high, unknown])

    if second_part:
        s_example = [None, second(preprocess(example))]
        s_input = [None, None]
        if not debugging:
            start = timeit.default_timer()
            s_input = [None, second(preprocess(input))]
            print(f"Time taken: {timeit.default_timer()-start}s")
        string_format(part='2', example=s_example, input=s_input, prev_answers=[low, high, unknown])
