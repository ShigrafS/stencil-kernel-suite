# Conway's Game of Life - Stencil Computation

This program simulates Conway's Game of Life using a 2D stencil update over a structured grid.

## Computation Model

- **Iteration:** The simulation uses nested loops over a 2D grid (row-major traversal).

The entire computation is performed using iterative stencil updates across discrete timesteps.

## Structure

- `initialize_grid_random`: initializes the simulation grid
- `stencil_kernel`: performs iterative stencil updates
- `render_grid`: terminal visualization
- `run_simulation`: main driver with timestep loop

## Run

```bash
python game_of_life_hpc.py
```

Default configuration:
- Grid: 20x40
- Steps: 100
- Delay: 0.05s
