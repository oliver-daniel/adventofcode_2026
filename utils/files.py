import os
import pathlib

def read(day: int):
    is_test = str(os.getenv('TEST')) in {'1', 'true'}
    test_infix = '.test' if is_test else ''
    with open(pathlib.Path('in') / f'{day}{test_infix}.txt') as f:
        contents = f.read()

    return contents.strip()