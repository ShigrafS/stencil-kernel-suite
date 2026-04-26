# Conway's Game of Life - Stencil Computation

This program simulates Conway's Game of Life using a 2D stencil update over a structured grid.

## Computation Model

- **Iteration:** The simulation utilizes nested `for` loops (row-major traversal) for the stencil updates. This iterative model is chosen to optimize grid traversal and avoid the overhead associated with deep recursive calls.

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
