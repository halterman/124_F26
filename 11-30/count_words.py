import string

counts: dict[str, int] = {}

punct = string.punctuation.replace('\'', '').replace('-', '')
with open('../11-20/mary.txt', 'r') as f:
    for line in f:
        line = line.strip()
        line = ''.join(ch for ch in line if ch not in punct)
        line = line.upper()
        words = line.split()
        for word in words:
            if word in counts:
                counts[word] += 1
            else:
                counts[word] = 1

for key, value in sorted(counts.items()):
    print(f'{key} -- {value}')


