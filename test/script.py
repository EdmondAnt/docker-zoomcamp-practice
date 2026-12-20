from pathlib import Path

path = Path(r'.')
current_file = Path(__file__).name

print(f'Files in {path}:')


for f in path.iterdir():
    if f.name == current_file:
        continue

    print("-",f.name)

    if f.is_file():
        with f.open() as l:
            print("content:",l.readline())
        
