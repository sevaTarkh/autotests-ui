from collections import Counter


def first_unique(s: str):
    counts = Counter(s)
    for index, ch in enumerate(s):
        if counts[ch] == 1:
            return index
    return -1
print(first_unique("swiwss"))
print(first_unique("aabb"))

def is_valid(s: str):
    storage = []
    pairs = {
        ')': '(',
        ']': '[',
        '}': '{',
    }
    for ch in s:
        if ch in '([{':
            storage.append(ch)
        elif ch in ')]}':
            if not storage or storage.pop() != pairs[ch]:
                return False
    return not storage
print(is_valid(')([[]])'))

def dedupe(items):
    new_set = set()
    result = []
    for i in items:
        if i not in new_set:
            result.append(i)
            new_set.add(i)
    return result
print(dedupe([3, 1, 3, 2, 1]))

def dedupe_by(items, key):
    seen = set()
    result = []
    for i in items:
        if key(i) not in seen:
            result.append(i)
            seen.add(key(i))
    return result

def error_lines_path(path):
    with open(path, 'r', encoding='utf-8') as file:
        for line in file:
            if 'ERROR' in line:
                yield line