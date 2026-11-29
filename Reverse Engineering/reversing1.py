# Practice Checker
SECRET = [114, 115, 115, 120]

def check(pw):
    step1 = [ord(c) for c in pw]       # 1. letters → numbers
    step2 = [n + 4 for n in step1]     # 2. add 4 to each
    step3 = step2[::-1]                 # 3. reverse the list
    return step3 == SECRET

# Reverse
SECRET = [114, 115, 115, 120]
undo3 = SECRET[::-1]                 # reverse again      → [120, 115, 115, 114]
undo2 = [n - 4 for n in undo3]      # subtract 4         → [116, 111, 111, 110]
print("".join(chr(n) for n in undo2))  # numbers → letters

$ python3 solve_practice.py
toon
$ python3 -c "from practice_check import check; print(check('toon'))"
True