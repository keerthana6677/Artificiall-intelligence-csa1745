# Simple Vacuum Cleaner Problem

def vacuum_cleaner(env, start_pos):
    pos = start_pos
    steps = 0
    print(f"Initial state: Room A={env['A']}, Room B={env['B']}, Vacuum at {pos}")

    while 'Dirty' in env.values():
        # Clean current position
        if env[pos] == 'Dirty':
            env[pos] = 'Clean'
            print(f"Cleaning room {pos}")
            steps += 1
        # Move to the other room
        pos = 'B' if pos == 'A' else 'A'
        print(f"Moving to room {pos}")
        steps += 1

    print(f"Final state: Room A={env['A']}, Room B={env['B']}")
    print(f"Total steps taken: {steps}")

# Example: Room A is Dirty, Room B is Dirty, Vacuum starts at A
environment = {'A': 'Dirty', 'B': 'Dirty'}
vacuum_cleaner(environment, 'A')
