# Syntecxhub_Maze-Solver-using-A-

A simple **A\* (A-star) maze solver** implemented in Python.

The script searches for the shortest path from **Start (`S`)** to **Goal (`G`)** on a fixed 2D grid, using:

- A priority queue (via `heapq`)
- **Manhattan distance** as the heuristic
- Path reconstruction using a `came_from` map

---

## Maze format

The maze is a list of rows in `maze_solver.py`, using the following symbols:

- `S` : start position
- `G` : goal position
- `#` : wall / obstacle (not traversable)
- `.` : free cell

Movement is 4-directional:

- up, down, left, right

---

## How it works (high level)

1. **Parse positions**: locate `S` and `G` in the grid.
2. **A\* search**:
   - `g_score[node]` tracks the cost from `S` to `node`.
   - Priority is based on `f_score = g_score + heuristic`.
   - The heuristic uses Manhattan distance to estimate remaining cost.
3. **Reconstruct path** once `G` is reached using `came_from`.
4. **Visualize** the path by printing the grid and marking the route with `*`.

---

## Running the solver

From the repository directory:

```bash
python maze_solver.py
```

---

## Output

- If a path is found:
  - Prints `Shortest Path Found!`
  - Prints the maze with the discovered path marked using `*`
  - Prints the path length (number of steps from `S` to `G`)

- If no path exists:
  - Prints `Goal is unreachable.`

---

## Notes

- The maze is currently **hard-coded** inside `maze_solver.py`.
- Since Manhattan distance is admissible for 4-direction movement, A\* will find a shortest path when one exists.
