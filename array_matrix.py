"""
Implements a simple Array and Matrix class from scratch.
"""

class Array:
    """A fixed-size array supporting insert, delete, and access by index."""
    def __init__(self, size):
        self.data = [None] * size

    def insert(self, index, value):
        """Insert value at index (overwrite if already present)."""
        if 0 <= index < len(self.data):
            self.data[index] = value

    def delete(self, index):
        """Delete value at index (set to None)."""
        if 0 <= index < len(self.data):
            self.data[index] = None

    def access(self, index):
        """Return value at index, or None if empty."""
        if 0 <= index < len(self.data):
            return self.data[index]

class Matrix:
    """A 2D array (list of lists) supporting basic operations."""
    def __init__(self, rows, cols):
        self.data = [[None] * cols for _ in range(rows)]

    def insert(self, row, col, value):
        self.data[row][col] = value

    def delete(self, row, col):
        self.data[row][col] = None

    def access(self, row, col):
        return self.data[row][col]

# Uncomment for demo:
# if __name__ == "__main__":
#     arr = Array(5)
#     arr.insert(0, 10)
#     arr.insert(3, 20)
#     print("Array:", arr.data)
#     arr.delete(0)
#     print("After delete:", arr.data)
#     mat = Matrix(2, 3)
#     mat.insert(0, 0, 7)
#     print("Matrix:", mat.data)
