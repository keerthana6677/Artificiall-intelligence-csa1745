from collections import deque

def bfs(graph, start):
    visited = set()        # Keep track of visited nodes
    queue = deque([start]) # Initialize queue with start node

    while queue:
        node = queue.popleft()   # Remove node from front of queue
        if node not in visited:
            print(node, end=" ")  # Process the node
            visited.add(node)
            # Add unvisited neighbors to the queue
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)

# Example graph (adjacency list)
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

# Run BFS starting from node 'A'
print("BFS traversal starting from node A:")
bfs(graph, 'A')
