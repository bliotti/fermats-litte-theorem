import math


def draw_clock(p: int, highlight: int | None = None, radius: int = 4):
    """
    Draw an ASCII 'clock' for Z/pZ, placing 0..p-1 around a circle.
    If highlight is not None, that residue is marked with '*'.
    """
    R = radius
    size = 2 * R + 1

    # grid[y][x] will store either an int (residue) or None
    grid = [[None for _ in range(size)] for _ in range(size)]

    for r in range(p):
        angle = 2 * math.pi * r / p + math.pi / 2  # angle around the circle, 0 at top
        x = int(round(R + (R - 1) * math.cos(angle)))
        y = int(round(R - (R - 1) * math.sin(angle)))
        # Don't overwrite an already-filled cell, just in case of rounding collisions
        if grid[y][x] is None:
            grid[y][x] = r

    # Print the grid
    for row in grid:
        line_parts = []
        for val in row:
            if val is None:
                line_parts.append("   ")  # empty cell: 3 spaces
            else:
                if val == highlight:
                    line_parts.append(f"*{val:2d}")  # highlight: star + 2-digit number
                else:
                    line_parts.append(f" {val:2d}")  # normal: space + 2-digit number
        print("".join(line_parts))


def show_powers_on_clock(p: int, a: int):
    """
    Show successive powers of a mod p on the clock:
    a^1, a^2, ..., a^(p-1).
    """
    print(f"\n=== Powers of a modulo p on a clock ===")
    print(f"p = {p}, a = {a}")
    for k in range(1, p):  # up to p-1
        val = pow(a, k, p)
        print(f"\nStep k = {k}:  {a}^{k} mod {p} = {val}")
        draw_clock(p, highlight=val, radius=(max(4 * p // 7, 4)))
    print("\nBy Fermat: a^(p-1) mod p should be 1; last highlight should land on 1.\n")


def fermat_demo(p: int):
    """
    Your original demo, unchanged except for label tweaks.
    """
    print(f"\nTesting Fermat’s Little Theorem for p = {p}:")
    for a in range(1, p):
        full = a ** (p - 1)
        lhs = full % p
        print(f"a={a:<2}  a^(p-1) = {full:<20}  →  {a}^({p-1}) % {p} = {lhs}")
    print("✔ Every a (1..p-1) gives remainder 1\n")


if __name__ == "__main__":
    # Original Fermat demo
    for prime in [5]:
        fermat_demo(prime)

    # Clock visualization example
    # Try p = 7, a = 3 (classic nice cycle)
    show_powers_on_clock(p=5, a=3)
