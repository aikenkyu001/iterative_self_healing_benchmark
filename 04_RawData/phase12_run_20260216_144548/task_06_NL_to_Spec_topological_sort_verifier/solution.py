def verify_topological_sort(graph, order):
    if len(graph) != len(order):
        return False
    
    for i, node in enumerate(order):
        if node not in graph[i]:
            return False
    
    visited = set()
    stack = []
    
    for node in order:
        if node not in visited:
            if not dfs(graph, node, visited, stack):
                return False
    
    return True

def dfs(graph, node, visited, stack):
    visited.add(node)
    stack.append(node)
    
    for neighbor in graph[order.index(node)]:
        if neighbor not in visited:
            if not dfs(graph, neighbor, visited, stack):
                return False
            stack.pop()
    
    while stack and stack[-1] != node:
        stack.pop()
    
    return True