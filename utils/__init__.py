import os

DEBUG = is_test = str(os.getenv('DEBUG')) in {'1', 'true'}   

def debug(*args, **kwargs):
    if DEBUG:
        print(*args, **kwargs)
