import numpy as np
def make_table(rows, columns):
    return np.arange(rows * columns).reshape(rows, columns).tolist()

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    arr = np.array(matrix)
    return arr[row_start:row_stop, column_start:column_stop].tolist()

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    arr = np.array(matrix).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()

def matrix_vector_product(matrix, vector):
    result = np.array(matrix) @ np.array(vector)
    return result.tolist()

def matrix_multiply(left, right):
    result = np.array(left) @ np.array(right)
    return result.tolist()

def transpose_matrix(matrix):
    return np.array(matrix).T.tolist()

def solve_system(matrix, vector):
    result = np.linalg.solve(np.array(matrix), np.array(vector))
    return np.round(result, 6).tolist()

def tensor_channel_mean(tensor):
    return np.array(tensor).mean(axis=-1).tolist()

def point_distance(first, second):
    dist = np.linalg.norm(np.array(first) - np.array(second))
    return round(float(dist), 6)
