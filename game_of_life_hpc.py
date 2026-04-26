import os
import time
import random


def initialize_grid_random(rows, cols):
    """Random initialization"""
    # Initialize domain
    return [[random.choice([0, 1]) for _ in range(cols)] for _ in range(rows)]

def count_neighbors_stencil(grid, r, c, rows, cols):
    """3x3 stencil"""
    # ITERATIVE STENCIL COMPUTATION
    # Each timestep is computed via full-domain iteration
    count = 0
    # 3x3 stencil logic
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if dr == 0 and dc == 0:
                continue
            
            # Periodic boundary conditions
            nr = (r + dr) % rows
            nc = (c + dc) % cols
            count += grid[nr][nc]
    return count

def stencil_kernel(current_grid, next_grid, rows, cols):
    """Stencil-based update kernel"""
    # ITERATION: structured grid traversal (row-major nested loops)
    # Iterate over domain
    for r in range(rows):
        for c in range(cols):
            neighbors = count_neighbors_stencil(current_grid, r, c, rows, cols)
            
            # Update rules
            if current_grid[r][c] == 1:
                if neighbors < 2 or neighbors > 3:
                    next_grid[r][c] = 0
                else:
                    next_grid[r][c] = 1
            else:
                if neighbors == 3:
                    next_grid[r][c] = 1
                else:
                    next_grid[r][c] = 0

def render_grid(grid, step, rows, cols):
    """Terminal rendering"""
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"Conway's Game of Life - HPC Stencil Demo")
    print(f"Step: {step} | Domain: {rows}x{cols}")
    
    output = []
    for row in grid:
        line = "".join(["#" if cell else "." for cell in row])
        output.append(line)
    print("\n".join(output))

def run_simulation(rows, cols, steps, delay):
    """Simulation driver"""
    
    # Double buffering setup
    grid_a = initialize_grid_random(rows, cols)
    grid_b = [[0 for _ in range(cols)] for _ in range(rows)]
    
    current_grid = grid_a
    next_grid = grid_b

    # Main loop
    try:
        for t in range(steps):
            render_grid(current_grid, t, rows, cols)
            
            # Compute step
            stencil_kernel(current_grid, next_grid, rows, cols)
            
            # Buffer swap
            current_grid, next_grid = next_grid, current_grid
            
            time.sleep(delay)
    except KeyboardInterrupt:
        print("\nSimulation terminated by user.")

if __name__ == "__main__":
    run_simulation(rows=20, cols=40, steps=100, delay=0.05)
