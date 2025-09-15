from ..cube.cube import Rubik
from ..algo.edge_corner import CornerEdge
import os, shutil

# Terminal color codes for each cube color
COLORS = {
    "white":  "\033[97m",       # bright white
    "yellow": "\033[38;5;220m", # warm golden yellow
    "red":    "\033[91m",       # bright red
    "orange": "\033[38;5;208m", # vivid orange
    "green":  "\033[38;5;46m",  # neon green
    "blue":   "\033[38;5;27m",  # deep vivid blue
    "x":      "\033[90m"        # gray fallback
}

RESET = "\033[0m"  # Reset terminal color

BLOCK = "██"    # Cube cell block
BLOCK_VISIBLE_W = 2
BETWEEN_FACES = " "  # Gap between faces
BETWEEN_FACES_W = 1
CELLS_PER_ROW = 3    # 3x3 faces

def colored_block(color_name: str) -> str:
    """
    Return a colored block for the given color name.

    Args:
        color_name (str): Name of the color.

    Returns:
        str: Colored block string for terminal output.
    """
    return COLORS.get(color_name.lower(), COLORS["x"]) + BLOCK + RESET

def face_to_lines(face):
    """
    Convert a 3x3 face to 3 lines of colored blocks.

    Args:
        face (list): 3x3 list of color names.

    Returns:
        list: List of strings, each representing a row of the face.
    """
    return ["".join(colored_block(c) for c in row) for row in face]

def show_cube(cube, move_no, center_in_terminal=True):
    """
    Display the cube net in the terminal (U, L, F, R, B, D).

    Args:
        cube (list): 6x3x3 list of color names.
        move_no (int): Current move number.
        center_in_terminal (bool): Center the cube display in the terminal.
    """
    # Clear the terminal for each frame
    os.system("cls" if os.name == "nt" else "clear")

    U, L, F, R, B, D = cube

    up    = face_to_lines(U)
    left  = face_to_lines(L)
    front = face_to_lines(F)
    right = face_to_lines(R)
    back  = face_to_lines(B)
    down  = face_to_lines(D)

    # Calculate visible widths for centering
    face_visible_w = CELLS_PER_ROW * BLOCK_VISIBLE_W
    middle_visible_w = (4 * face_visible_w) + (3 * BETWEEN_FACES_W)
    pad_single_face = (middle_visible_w - face_visible_w) // 2

    # Get terminal width for global centering
    term_cols = shutil.get_terminal_size((80, 20)).columns
    global_left_pad = (term_cols - middle_visible_w) // 2 if center_in_terminal else 0

    pad_top_bottom = " " * (global_left_pad + pad_single_face)
    pad_middle = " " * global_left_pad

    # Print UP face
    for row in up:
        print(pad_top_bottom + row)

    # Print LEFT, FRONT, RIGHT, BACK faces in a row
    for i in range(3):
        line = left[i] + BETWEEN_FACES + front[i] + BETWEEN_FACES + right[i] + BETWEEN_FACES + back[i]
        print(pad_middle + line)

    # Print DOWN face
    for row in down:
        print(pad_top_bottom + row)
    
    print("Move: ", move_no)

# --- Main visualization logic ---

cube = Rubik()
sol = CornerEdge(cube)

# Scramble the cube and record the scramble moves
cube.scramble()
scramble_moves = cube.moves_data

# Solve the cube and record the solution moves
sol.solve()
solve_moves = cube.moves_data.split(" ")[len(scramble_moves.split(" ")): ]
cube.reset()
cube.moves(scramble_moves)

# Hide cursor for animation
print("\033[?25l", end="")

# Animate each move in the solution
for no, i in enumerate(solve_moves):
    cube.moves(i)
    show_cube(cube.cubies, no)
    
print("beat this...:)")
# Unhide cursor after animation
print("\033[?25h", end="")