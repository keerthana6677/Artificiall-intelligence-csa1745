from collections import deque

# Check if state is valid
def is_valid(state):
    m_left, c_left, m_right, c_right, _ = state
    if (m_left < 0 or c_left < 0 or m_right < 0 or c_right < 0):
        return False
    if (m_left > 0 and m_left < c_left):   # left bank constraint
        return False
    if (m_right > 0 and m_right < c_right): # right bank constraint
        return False
    return True

# BFS to solve problem
def missionaries_cannibals():
    start = (3, 3, 0, 0, 1)   # (M_left, C_left, M_right, C_right, boat_pos: 1=left,0=right)
    goal  = (0, 0, 3, 3, 0)

    q = deque()
    q.append((start, [start]))
    visited = set()

    while q:
        state, path = q.popleft()
        if state == goal:
            return path
        if state in visited:
            continue
        visited.add(state)

        m_left, c_left, m_right, c_right, boat = state

        if boat == 1:  # boat on left bank
            moves = [ (1,0), (2,0), (0,1), (0,2), (1,1) ]
            for m, c in moves:
                new_state = (m_left - m, c_left - c, m_right + m, c_right + c, 0)
                if is_valid(new_state):
                    q.append((new_state, path + [new_state]))
        else:  # boat on right bank
            moves = [ (1,0), (2,0), (0,1), (0,2), (1,1) ]
            for m, c in moves:
                new_state = (m_left + m, c_left + c, m_right - m, c_right - c, 1)
                if is_valid(new_state):
                    q.append((new_state, path + [new_state]))
    return None

# Run
solution = missionaries_cannibals()
if solution:
    print("Solution found! Steps:")
    for step in solution:
        print(step)
else:
    print("No solution possible.")
