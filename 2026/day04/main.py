import os
import timeit 
from pathlib import Path

def preprocess(input_lines: list[int]):
    return [[char for char in line] for line in input_lines.split('\n')]

def find_shortest_repeat(barcode):
    def find_common_color(repeat):
        matches = [set('?') for _ in range(repeat)]

        for i in range(len(barcode)):
            matches[i % repeat].add(barcode[i])
            if len(matches[i % repeat]) > 2:
                return False

        return True

    for repeat in range(1, len(barcode)):
        if find_common_color(repeat):
            return repeat

    return len(barcode)

def first(input):
    sum = 0

    for barcode in input:
        sum += find_shortest_repeat(barcode)

    return sum

def second(input):
    new_input = [char for line in input for char in line]
    
    return find_shortest_repeat(new_input)

if __name__ == "__main__":
    path = os.path.dirname(os.path.realpath(__file__))

    f_ex = Path(path + '/example1.txt').read_text()
    s_ex = Path(path + '/example2.txt').read_text()
    input = Path(path + '/input.txt').read_text()

    second_part = True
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

    f_example = [16, first(preprocess(f_ex))]
    f_input = [None, None]
    if not debugging:
        start = timeit.default_timer()
        f_input = [8221, first(preprocess(input))]
        print(f"Time taken: {timeit.default_timer()-start}s")
    string_format(part='1', example=f_example, input=f_input, prev_answers=[low, high, unknown])

    if second_part:
        s_example = [16, second(preprocess(s_ex))]
        s_input = [None, None]
        if not debugging:
            start = timeit.default_timer()
            s_input = [1837, second(preprocess(input))]
            print(f"Time taken: {timeit.default_timer()-start}s")
        string_format(part='2', example=s_example, input=s_input, prev_answers=[low, high, unknown])
