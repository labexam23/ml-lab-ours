def hill_climbing(graph, start, goal, heuristic): 
    current = start
    path = [current]

    while current != goal: 
        neighbors = graph[current] 
        if not neighbors:
            print(f"No more neighbors to explore from {current}. Stuck at local maxima.") 
            return path
        
        
        next_node = min(neighbors, key=lambda x: heuristic[x])
        
        if heuristic[next_node] >= heuristic[current]:
            print(f"Reached local maxima at {current}. Stopping search.") 
            return path

        current = next_node 
        path.append(current)

    return path   



graph = {
    'A': ['B', 'C', 'D'],
    'B': ['A', 'E'],
    'C': ['A', 'E', 'D', 'F'],
    'D': ['A', 'F', 'C'],
    'E': ['B', 'C', 'H'],
    'F': ['G', 'C', 'D'],
    'G': [],
    'H': ['E', 'G']
}

start = 'A' 
goal = 'G'

heuristic = { 
    'A': 40,
    'B': 32,
    'C': 25,
    'D': 35,
    'E': 19,
    'F': 17,
    'G': 0,
    'H': 10
}


result = hill_climbing(graph, start, goal, heuristic) 
if result and result[-1] == goal:
    print(f"Path found from {start} to {goal}: {result}")
else:
    print(f"No path found from {start} to {goal}. Reached: {result[-1]}")
