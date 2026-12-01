#!/usr/bin/env python3.9
""" Multiply two matrices concurrently """

from typing import List
import random
from multiprocessing import Pool

Row = List[int]
Matrix = List[Row]


def matrix_multiply(matrix_a: Matrix, matrix_b: Matrix) -> Matrix:
    """ Multiply two matrices, calculating each row of the solution
    concurrently. """
    num_rows_a = len(matrix_a)
    num_cols_a = len(matrix_a[0])
    num_rows_b = len(matrix_b)
    num_cols_b = len(matrix_b[0])
    if num_cols_a != num_rows_b:
        raise ArithmeticError(
            f"Invalid dimensions; Cannot multiply "
            f"{num_rows_a}x{num_cols_a}*{num_rows_b}x{num_cols_b}"
        )

    pool = Pool()
    results = pool.map(
        process_row,
        [(matrix_a, matrix_b, i) for i in range(num_rows_a)])
    pool.close()
    pool.join()
    return results


def process_row(args: tuple) -> Row:
    """ Creates 1 row of the solution_matrix """
    matrix_a, matrix_b, row_idx = args
    num_cols_a = len(matrix_a[0])
    num_cols_b = len(matrix_b[0])

    result_row = [0] * num_cols_b
    for j in range(num_cols_b):  # for each col in result row
        for k in range(num_cols_a):  # dot product of a's row_idx row and b's jth column
            result_row[j] += matrix_a[row_idx][k] * matrix_b[k][j]
    return result_row


if __name__ == "__main__":
    cols = 4
    rows = 2
    A = [[random.randint(0, 10) for _ in range(cols)]
         for _ in range(rows)]
    print(f"matrix A: {A}")
    B = [[random.randint(0, 10) for _ in range(rows)]
         for _ in range(cols)]
    print(f"matrix B: {B}")
    C = matrix_multiply(A, B)
    print(f"matrix C: {C}")
