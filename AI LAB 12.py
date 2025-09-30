from collections import deque

def water_jug(m, n, d):
    visited = set()
    q = deque()
    q.append((0, 0))   # start state (0,0)

    while q:
        a, b = q.popleft()

        # If target found
        if a == d or b == d:
            print(f"Solution found: Jug1={a}, Jug2={b}")
            return True

        if (a, b) in visited:
            continue
        visited.add((a, b))

        # Possible operations
        q.append((m, b))        # Fill Jug1
        q.append((a, n))        # Fill Jug2
        q.append((0, b))        # Empty Jug1
        q.append((a, 0))        # Empty Jug2
        # Pour Jug1 -> Jug2
        q.append((a - min(a, n - b), b + min(a, n - b)))
        # Pour Jug2 -> Jug1
        q.append((a + min(b, m - a), b - min(b, m - a)))

    print("No solution possible.")
    return False

# Example: Jug1=4L, Jug2=3L, Target=2L
water_jug(4, 3, 2)
