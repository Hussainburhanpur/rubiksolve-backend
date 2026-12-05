import kociemba
from collections import Counter


CORNER_FACELETS = [
    [8, 9, 20],    # URF
    [6, 18, 38],   # UFL
    [0, 36, 47],   # ULB
    [2, 45, 11],   # UBR
    [29, 26, 15],  # DFR
    [27, 44, 24],  # DLF
    [33, 53, 42],  # DBL
    [35, 17, 51],  # DRB
]

CORNER_COLORS = [
    ["U", "R", "F"],
    ["U", "F", "L"],
    ["U", "L", "B"],
    ["U", "B", "R"],
    ["D", "F", "R"],
    ["D", "L", "F"],
    ["D", "B", "L"],
    ["D", "R", "B"],
]

EDGE_FACELETS = [
    [5, 10],   # UR
    [7, 19],   # UF
    [3, 37],   # UL
    [1, 46],   # UB
    [32, 16],  # DR
    [28, 25],  # DF
    [30, 43],  # DL
    [34, 52],  # DB
    [23, 12],  # FR
    [21, 41],  # FL
    [50, 39],  # BL
    [48, 14],  # BR
]

EDGE_COLORS = [
    ["U", "R"],
    ["U", "F"],
    ["U", "L"],
    ["U", "B"],
    ["D", "R"],
    ["D", "F"],
    ["D", "L"],
    ["D", "B"],
    ["F", "R"],
    ["F", "L"],
    ["B", "L"],
    ["B", "R"],
]


def permutation_parity(permutation):
    parity = 0

    for i in range(len(permutation)):
        for j in range(i + 1, len(permutation)):
            if permutation[i] > permutation[j]:
                parity ^= 1

    return parity


def validate_cube(cube: str):

    if not isinstance(cube, str):
        return False, "Cube must be a string."

    if len(cube) != 54:
        return False, "Cube string must contain exactly 54 stickers."

    allowed = {"U", "R", "F", "D", "L", "B"}

    if any(ch not in allowed for ch in cube):
        return False, "Cube contains invalid characters."

    counts = Counter(cube)

    for face in allowed:
        if counts[face] != 9:
            return False, f"Face '{face}' must appear exactly 9 times."

    # Check that all six center stickers are correct.
    centers = [4, 13, 22, 31, 40, 49]
    expected = ["U", "R", "F", "D", "L", "B"]

    for index, face in zip(centers, expected):
        if cube[index] != face:
            return False, "Cube center colors are incorrectly positioned."

    # Validate corners.
    corner_permutation = []
    corner_orientation_sum = 0

    for corner in CORNER_FACELETS:
        colors = [cube[index] for index in corner]

        orientation = None

        for i in range(3):
            if colors[i] in ("U", "D"):
                orientation = i
                break

        if orientation is None:
            return False, "Invalid corner orientation."

        corner_orientation_sum += orientation

        color1 = colors[(orientation + 1) % 3]
        color2 = colors[(orientation + 2) % 3]

        piece = None

        for i, expected_colors in enumerate(CORNER_COLORS):
            if (
                expected_colors[1] == color1
                and expected_colors[2] == color2
            ):
                piece = i
                break

        if piece is None:
            return False, "Invalid corner combination."

        corner_permutation.append(piece)

    if len(set(corner_permutation)) != 8:
        return False, "Duplicate or missing corner detected."

    if corner_orientation_sum % 3 != 0:
        return False, "Corner twist detected. Cube is impossible."

    # Validate edges.
    edge_permutation = []
    edge_orientation_sum = 0

    for edge in EDGE_FACELETS:
        colors = [cube[index] for index in edge]

        piece = None
        orientation = None

        for i, expected_colors in enumerate(EDGE_COLORS):

            if colors == expected_colors:
                piece = i
                orientation = 0
                break

            if colors == expected_colors[::-1]:
                piece = i
                orientation = 1
                break

        if piece is None:
            return False, "Invalid edge combination."

        edge_permutation.append(piece)
        edge_orientation_sum += orientation

    if len(set(edge_permutation)) != 12:
        return False, "Duplicate or missing edge detected."

    if edge_orientation_sum % 2 != 0:
        return False, "Edge flip detected. Cube is impossible."

    # Corner and edge permutation parity must match.
    corner_parity = permutation_parity(corner_permutation)
    edge_parity = permutation_parity(edge_permutation)

    if corner_parity != edge_parity:
        return False, "Corner and edge permutation parity mismatch."

    # Final solver check.
    try:
        kociemba.solve(cube)
    except Exception:
        return False, "This cube configuration is not physically valid."

    return True, "OK"