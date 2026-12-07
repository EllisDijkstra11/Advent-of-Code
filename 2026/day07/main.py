import os
import timeit
from pathlib import Path
from sympy import Symbol, Eq, linsolve, simplify

def preprocess(input_lines: list[int]):
    found = {}
    distance = []
    between = []
    equations = []
    variables = {}

    def get_or_create(ID):
        if ID not in variables:
            variables[ID] = (
                Symbol(f"{ID}_x"),
                Symbol(f"{ID}_y")
            )
        return variables[ID]

    for line in input_lines.split('\n'):
        if 'at' in line:
            ID, location = tuple(line.split(' is at '))
            coordinates = tuple(map(int, location.split(',')))
            found[ID] = coordinates

            target = get_or_create(ID)
            equations.extend([
                Eq(target[0], coordinates[0]),
                Eq(target[1], coordinates[1])
            ])
        elif 'between' in line:
            ID, neighbors = tuple(line.split(' is between '))
            first, second = neighbors.split(' and ')
            between.append([ID, [first, second]])

            target = get_or_create(ID)
            first_pos = get_or_create(first)
            second_pos = get_or_create(second)
            equations.extend([
                Eq(2 * target[0], first_pos[0] + second_pos[0]),
                Eq(2 * target[1], first_pos[1] + second_pos[1])
            ])
        else:
            ID, location = tuple(line.split(' is '))
            location, reference = tuple(location.split(' from '))
            coordinates = tuple(map(int, location.split(',')))
            distance.append([ID, [int(coordinates[0]), int(coordinates[1])], reference])

            target = get_or_create(ID)
            ref = get_or_create(reference)
            equations.extend([
                Eq(target[0], ref[0] + coordinates[0]),
                Eq(target[1], ref[1] + coordinates[1])
            ])
            
    return [found, distance, between, equations, variables]

def first(input):
    found, distance, between, _, _ = input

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
    _, _, _, equations, variables = input

    all_variables = [coordinate for pair in variables.values() for coordinate in pair]

    solution_set = linsolve(equations, all_variables)
    solution = next(iter(solution_set))

    free_variables = set().union(
        *(value.free_symbols for value in solution)
    )
    substitutions = {variable: 0 for variable in free_variables}
    solution = [
        simplify(value.subs(substitutions))
        for value in solution
    ]

    pos_x, pos_y = variables['X']

    index_x = all_variables.index(pos_x)
    index_y = all_variables.index(pos_y)

    return f'{solution[index_x]},{solution[index_y]}'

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
        f_input = ['18916,12073', first(preprocess(input))]
        print(f"Time taken: {timeit.default_timer()-start}s")
    string_format(part='1', example=f_example, input=f_input, prev_answers=[low, high, unknown])

    if second_part:
        s_example = [None, second(preprocess(example))]
        s_input = [None, None]
        if not debugging:
            start = timeit.default_timer()
            s_input = ['17483,13992', second(preprocess(input))]
            print(f"Time taken: {timeit.default_timer()-start}s")
        string_format(part='2', example=s_example, input=s_input, prev_answers=[low, high, unknown])
