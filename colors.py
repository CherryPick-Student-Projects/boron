"""
ANSI escape code helpers for coloring prompts by nesting depth and user inputs.
"""

RESET = "\033[0m"
INPUT_COLOR = "\033[38;2;255;234;0m"  # #ffea00

DEPTH_COLORS = (
    "\033[38;2;255;255;255m",  # Depth 0: #FFFFFF
    "\033[38;2;0;0;255m",      # Depth 1: #0000FF
    "\033[38;2;0;255;0m",      # Depth 2: #00FF00
    "\033[38;2;255;84;84m",    # Depth >= 3: #FF5454
)


def get_depth_color(depth: int) -> str:
    """Return the ANSI foreground color escape code for the given nesting depth."""
    if depth < 0:
        depth = 0
    return DEPTH_COLORS[min(depth, 3)]


def colored_input(prompt: str, depth: int = 0) -> str:
    """Display prompt colored by depth and color user input in yellow (#ffea00)."""
    try:
        return input(f"{get_depth_color(depth)}{prompt}{INPUT_COLOR}")
    finally:
        print(RESET, end="", flush=True)
