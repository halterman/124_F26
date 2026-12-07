with open('genesis.txt', 'r') as f:
    for line in f:
        words = line.strip().split()
        chapter_verse, *text = words
        print(f'{chapter_verse} --> {text}') 