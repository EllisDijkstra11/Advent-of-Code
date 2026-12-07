import os
import timeit 
from pathlib import Path
import sys

# the setrecursionlimit function is
# used to modify the default recursion
# limit set by python. Using this, 
# we can increase the recursion limit
# to satisfy our needs

sys.setrecursionlimit(10**9)

def preprocess(input_lines: list[int]):
    return [char for char in input_lines[1:-1].split('] [')]

def press_button(value, button):
    if '*' in button:
        new = int(value) * int(button[1])
    elif '/' in button:
        new = int(value) // int(button[1])
    elif '->' in button:
        old = list(value)
        for i in range(len(old)):
            if old[i] == button[0]:
                old[i] = button[-1]
        new = ''.join(old)
    elif button == 'oct':
        new = oct(int(value))[2:]
    elif button == 'bksp':
        new = value[:-1]
        if new == '':
            new = '0'
    else:
        new = int(value) * 10 + int(button)
    # print('value =', value, '  |   button =', button, '  |   new =', new)

    return str(new)

def find_combinations(value, values, buttons, presses, max_presses):
    old = value

    for button in buttons:
        new = press_button(old, button)
        if len(new) > 4 or (new in values and max_presses > 10):
        # if len(new) > 4 or new == old:
            # print(len(new)> 4, new in values, new)
            continue
        # print(new, presses, button)

        # print(new, old)
        values.add(new)
        presses_copy = presses.copy()
        presses_copy.append(button)
        # print('values', values)
        
        if len(presses_copy) < max_presses:
            values = find_combinations(new, values, buttons, presses_copy, max_presses)

    return values

def first(input):
    combinations = find_combinations('0', set('0'), input, [], 3)
    return sum([int(val) for val in combinations])
    pass

def second(input):
    combinations = find_combinations('0', set('0'), input, [], 10000000)
    return sum([int(val) for val in combinations])
    pass

if __name__ == "__main__":
    path = os.path.dirname(os.path.realpath(__file__))

    example = Path(path + '/example.txt').read_text()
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

    f_example = [4268, first(preprocess(example))]
    f_input = [None, None]
    if not debugging:
        start = timeit.default_timer()
        f_input = [25445, first(preprocess(input))]
        print(f"Time taken: {timeit.default_timer()-start}s")
    string_format(part='1', example=f_example, input=f_input, prev_answers=[low, high, unknown])

    if second_part:
        s_example = [35332647, second(preprocess(example))]
        s_input = [None, None]
        if not debugging:
            start = timeit.default_timer()
            s_input = [38265882, second(preprocess(input))]
            print(f"Time taken: {timeit.default_timer()-start}s")
        string_format(part='2', example=s_example, input=s_input, prev_answers=[low, high, unknown])
