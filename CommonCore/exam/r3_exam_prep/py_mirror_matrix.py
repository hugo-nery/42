"""
Given a 2D matrix (list of lists), return a new matrix where each row
is reversed.

"""

def mirror_matrix(matrix: list[list[int]]) -> list[list[int]]:
    for r in matrix:
        r.reverse()

    return matrix


if __name__ == "__main__":
    print("out:", mirror_matrix([[1,2,3],[4,5,6]]))
    print("exp: [[3, 2, 1], [6, 5, 4]]\n")

    print("out:", mirror_matrix([[1,2],[3,4],[5,6]]))
    print("exp: [[2, 1], [4, 3], [6, 5]]\n")

    print("out:", mirror_matrix([[7]]))
    print("exp: [[7]]\n")

    print("out:", mirror_matrix([[1,2,3,4]]))
    print("exp: [[4, 3, 2, 1]]\n")

    print("out:", mirror_matrix([[-1,-2],[-3,-4]]))
    print("exp: [[-2, -1], [-4, -3]]\n")
