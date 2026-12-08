import os
import timeit 
from pathlib import Path

def preprocess(input_lines: list[int]):
    seed, start, length = input_lines.split('\n')
    _, seed = seed.split(': ')
    _, start = start.split(': ')
    _, length = length.split(': ')
    return [seed, int(start), int(length)]

def first(input):
    seed, start, length = input

    seed += seed[:1]
    index = 2
    while len(seed) < start + length:
        add = seed[index-1:index+index-1]
        seed += add[::-1]
        index += 1

    return seed[start-1:start+length-1]

def second(input):
    seed, start, length = input
    start += 100000000000000

    def block_search(target):
        block_length = 1
        block_start = 0

        while block_start + block_length < target:
            block_start += block_length
            block_length += 1

        return (block_start, block_length)

    password = ''
    start = 1
    for i in range(length):
        index = start - 1 + i
        
        while index >= len(seed):
            total_offset = index - len(seed)
            target = total_offset + 1
            block_start, block_length = block_search(target)
            block_offset = total_offset - block_start
            index = 2 * (block_length - 1) - block_offset
            # print('\ntotal_offset', total_offset)
            # print('target', target)
            # print('block_start', block_start, '| block_length', block_length)
            # print('block_offset', block_offset)
            # print('index', index)

        password += seed[index:index+1]

    return password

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
        print(f"{str('Part ' + part + ' - Example input').ljust(25)} {str('('+ str(example[0]) + ')').rjust(20)}: {example[1]}")

        if not debugging:
            low, high, unknown = prev_answers
            final_answer = input[0] is not None

            print(f"{str('Part ' + part + ' - Too low').ljust(41)}: {max(low)}") if low and not final_answer else False
            [print(f"{str('Part ' + part + ' - Wrong answer').ljust(41)}: {u}") for u in unknown] if unknown and not final_answer else False

            print(f"{str('Part ' + part + ' - Actual input').ljust(25)} {str('('+ str(input[0]) + ')').rjust(20)}: {input[1]}") if final_answer \
                else print(f"{str('Part ' + part + ' - Actual input').ljust(41)}: {input[1]}") 

            print(f"{str('Part ' + part + ' - Too high').ljust(41)}: {min(high)}") if high and not final_answer else False
            print("\n")

    f_example = ['dceacbed', first(preprocess(example))]
    f_input = [None, None]
    if not debugging:
        start = timeit.default_timer()
        f_input = ['pqrpnrkjpnhgkjpq', first(preprocess(input))]
        print(f"Time taken: {timeit.default_timer()-start}s")
    string_format(part='1', example=f_example, input=f_input, prev_answers=[low, high, unknown])

    if second_part:
        s_example = ['edebcaac', second(preprocess(example))]
        s_input = [None, None]
        if not debugging:
            start = timeit.default_timer()
            s_input = ['rhgkkrnhgkjpqrhg', second(preprocess(input))]
            print(f"Time taken: {timeit.default_timer()-start}s")
        string_format(part='2', example=s_example, input=s_input, prev_answers=[low, high, unknown])
