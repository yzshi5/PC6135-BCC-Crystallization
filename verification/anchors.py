"""Check the exact two-shell coordination bound used in the BCC proof.

All computations use Python integers. Run with Python 3.10 or later.
"""

from itertools import product

if not __debug__:
    raise RuntimeError("Enable Python assertions to run this certificate.")


DISTANCES_SQUARED = (3, 4, 8, 11, 12, 16)
SHELLS_SQUARED = (3, 4)


def allowed_doubled_dots(first_shell, second_shell):
    """Possible doubled dot products, via the squared distance identity."""
    dots = [first_shell + second_shell - distance
            for distance in DISTANCES_SQUARED]
    return tuple(dot for dot in dots if dot * dot <= 4 * first_shell * second_shell)


def sign(number):
    return (number > 0) - (number < 0)


def anchored_compatibility(first_shell, second_shell, distance):
    """List all additional vectors compatible with two fixed independent anchors."""
    anchor_dot = first_shell + second_shell - distance
    determinant = 4 * first_shell * second_shell - anchor_dot * anchor_dot
    if determinant <= 0:
        return None

    def projected_dot(first, second):
        # This is the doubled dot product of the planar projections,
        # multiplied by determinant.
        return (2 * second_shell * first[0] * second[0]
                + 2 * first_shell * first[1] * second[1]
                - anchor_dot * (first[0] * second[1] + first[1] * second[0]))

    candidates = []
    for shell in SHELLS_SQUARED:
        for coordinates in product(allowed_doubled_dots(first_shell, shell),
                                   allowed_doubled_dots(second_shell, shell)):
            height_squared = 2 * shell * determinant - projected_dot(coordinates, coordinates)
            if height_squared < 0:
                continue
            signs = (-1, 1) if height_squared else (0,)
            candidates.extend((shell, coordinates, height_squared, direction) for direction in signs)

    adjacency = [set() for _ in candidates]
    for index, (first_radius, first, first_height, first_sign) in enumerate(candidates):
        for other_index, (second_radius, second, second_height, second_sign) in enumerate(candidates[:index]):
            planar = projected_dot(first, second)
            for doubled_dot in allowed_doubled_dots(first_radius, second_radius):
                difference = doubled_dot * determinant - planar
                if (difference * difference == first_height * second_height
                        and sign(difference) == first_sign * second_sign):
                    adjacency[index].add(other_index)
                    adjacency[other_index].add(index)
                    break
    return adjacency


def core_sizes(adjacency, minimum_degree):
    """Return counts after repeatedly deleting vertices of too-small degree."""
    remaining = set(range(len(adjacency)))
    counts = [len(remaining)]
    while remaining:
        survivors = {vertex for vertex in remaining
                     if len(adjacency[vertex] & remaining) >= minimum_degree}
        if survivors == remaining:
            break
        counts.append(len(survivors))
        remaining = survivors
    return counts


def squared_distance(first, second):
    return sum((a - b) ** 2 for a, b in zip(first, second))


def main():
    cube = list(product((-1, 1), repeat=3))
    axes = [tuple(2 * direction * (coordinate == axis) for coordinate in range(3))
            for axis in range(3) for direction in (-1, 1)]
    witness = cube + axes
    origin = (0, 0, 0)
    assert all(squared_distance(point, origin) in SHELLS_SQUARED for point in witness)
    assert all(squared_distance(point, other) in DISTANCES_SQUARED
               for index, point in enumerate(witness) for other in witness[:index])

    witness_anchor_types = {
        (*sorted((squared_distance(point, origin), squared_distance(other, origin))),
         squared_distance(point, other))
        for index, point in enumerate(witness) for other in witness[:index]
    }
    print("Squared anchor lengths | squared anchor distance | candidate and 11-core counts")
    for first, second in ((3, 3), (3, 4), (4, 4)):
        for distance in DISTANCES_SQUARED:
            adjacency = anchored_compatibility(first, second, distance)
            if adjacency is None:
                continue
            counts = core_sizes(adjacency, 11)
            assert counts[-1] <= 12
            assert (counts[-1] == 12) == ((first, second, distance) in witness_anchor_types)
            print(f"{first}, {second} | {distance:2d} | " + " -> ".join(map(str, counts)))
    print("Verified maximum 14 and uniqueness up to orthogonal maps.")


if __name__ == "__main__":
    main()
