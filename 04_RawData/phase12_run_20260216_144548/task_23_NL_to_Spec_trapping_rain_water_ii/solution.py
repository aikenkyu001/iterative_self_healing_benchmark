import heapq

def trapping_rain_water_ii(height_map):
    rows = len(height_map)
    cols = len(height_map[0])
    
    if rows < 3 or cols < 3:
        return 0
    
    total_water_trapped = 0
    min_heap = []
    visited = [[False for _ in range(cols)] for _ in range(rows)]
    
    # Add border cells to min-heap
    for r in range(rows):
        if not visited[r][0]:
            heapq.heappush(min_heap, (height_map[r][0], r, 0))
            visited[r][0] = True
        if not visited[r][cols - 1]:
            heapq.heappush(min_heap, (height_map[r][cols - 1], r, cols - 1))
            visited[r][cols - 1] = True
    
    for c in range(cols):
        if not visited[0][c]:
            heapq.heappush(min_heap, (height_map[0][c], 0, c))
            visited[0][c] = True
        if not visited[rows - 1][c]:
            heapq.heappush(min_heap, (height_map[rows - 1][c], rows - 1, c))
            visited[rows - 1][c] = True
    
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
    while min_heap:
        current_height, r, c = heapq.heappop(min_heap)
        
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            
            if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc]:
                visited[nr][nc] = True
                neighbor_height = height_map[nr][nc]
                water_trapped_at_neighbor = max(0, current_height - neighbor_height)
                total_water_trapped += water_trapped_at_neighbor
                new_boundary_height = max(current_height, neighbor_height)
                heapq.heappush(min_heap, (new_boundary_height, nr, nc))
    
    return total_water_trapped