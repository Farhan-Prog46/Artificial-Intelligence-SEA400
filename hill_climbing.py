# Step 4 - Hill Climbing (Simple Version)

def hill_climbing_2d(heights, start_pos):
    rows = len(heights)
    cols = len(heights[0])

    r, c = start_pos
    sideways_left = 2   # you are allowed 2 sideways moves total

    while True:
        current_height = heights[r][c]

        # Neighbours in the required order: left, right, up, down
        neighbours = []
        if c - 1 >= 0:
            neighbours.append((r, c - 1))   # left
        if c + 1 < cols:
            neighbours.append((r, c + 1))   # right
        if r - 1 >= 0:
            neighbours.append((r - 1, c))   # up
        if r + 1 < rows:
            neighbours.append((r + 1, c))   # down

        best_pos = (r, c)
        best_height = current_height

        # Find the neighbour with the highest height
        for nr, nc in neighbours:
            if heights[nr][nc] > best_height:
                best_height = heights[nr][nc]
                best_pos = (nr, nc)

        # Case 1: Move to a higher neighbour
        if best_height > current_height:
            r, c = best_pos
            continue

        # Case 2: No higher neighbour → try sideways move if allowed
        if sideways_left > 0:
            for nr, nc in neighbours:
                if heights[nr][nc] == current_height:
                    r, c = (nr, nc)
                    sideways_left -= 1
                    break
            else:
                # No equal neighbour either → stop
                return (r, c), heights[r][c]
        else:
            # No sideways moves left → stop
            return (r, c), heights[r][c]


# -------------------------
# Test it (you can change this)
# -------------------------
if __name__ == "__main__":
    heights = [
        [1, 2, 3],
        [2, 5, 2],
        [1, 2, 1]
    ]

    start = (0, 0)   # change this to A, B, C later
    final_pos, final_height = hill_climbing_2d(heights, start)

    print("Final position:", final_pos)
    print("Final height:", final_height)
