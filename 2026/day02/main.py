import os
import timeit 
from pathlib import Path

def preprocess(input_lines: list[str]):
    return [char for char in input_lines]

def first(input):
    order = ['r', 'o', 'y', 'g', 'b', 'v', 'r', 'o', 'y', 'g', 'b', 'v']
    steps = {}
    for i in range(6):
        current = order[i]
        steps[current] = {}
        for j in range(1, 7):
            next = order[i+j]
            steps[current][next] = j

    sum = 0
    current = "r"
    for next in input:
        sum += steps[current][next]
        current = next

    return sum


def second(input):
    order = ['r', 'v', 'b', 'g', 'y', 'o']
    input.sort(key=lambda val: order.index(val))

    return first(input)

if __name__ == "__main__":
    path = os.path.dirname(os.path.realpath(__file__))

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
            print("\n")

    f_example = [[16, first(preprocess("obbvb"))], [11, first(preprocess("roygbv"))], [30, first(preprocess("vbgyor"))], [35, first(preprocess("vvvvvv"))]]
    f_input = [None, None]
    if not debugging:
        start = timeit.default_timer()
        f_input = [3686, first(preprocess(input))]
        print(f"Time taken: {timeit.default_timer()-start}s")
    string_format(part='1', examples=f_example, input=f_input, prev_answers=[low, high, unknown])

    if second_part:
        s_example = [[32, second(preprocess("rybryb"))], [33, second(preprocess("vrvbvg"))], [55, second(preprocess("groovyyoyo"))], [103, second(preprocess("roygbvroygbvroygbv"))]]
        s_input = [None, None]
        if not debugging:
            start = timeit.default_timer()
            s_input = [5995, second(preprocess(input))]
            print(f"Time taken: {timeit.default_timer()-start}s")
        string_format(part='2', examples=s_example, input=s_input, prev_answers=[low, high, unknown])
