import itertools

def solve_cryptarithmetic():
    letters = 'SENDMORY'   # Unique letters
    digits = '0123456789'

    for perm in itertools.permutations(digits, len(letters)):
        s = dict(zip(letters, perm))

        # No leading zeros
        if s['S'] == '0' or s['M'] == '0':
            continue

        send = int(s['S']+s['E']+s['N']+s['D'])
        more = int(s['M']+s['O']+s['R']+s['E'])
        money = int(s['M']+s['O']+s['N']+s['E']+s['Y'])

        if send + more == money:
            print(f"SEND={send}, MORE={more}, MONEY={money}")
            return

solve_cryptarithmetic()
