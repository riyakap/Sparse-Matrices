"""

Unit tests for MatrixEntry and SparseMatrix classes
"""

import unittest
from assignment02 import MatrixEntry, SparseMatrix


class TestMatrixEntry(unittest.TestCase):

    def test_matrix_entry_creation(self):
        """Test MatrixEntry creation and basic properties."""
        entry = MatrixEntry(2, 100)
        self.assertEqual(entry.col, 2)
        self.assertEqual(entry.value, 100)

    def test_matrix_entry_equality(self):
        """Test MatrixEntry equality comparison."""
        entry1 = MatrixEntry(2, 100)
        entry2 = MatrixEntry(2, 200)  # Same column, different value
        entry3 = MatrixEntry(3, 100)  # Different column, same value

        # Entries with same column should be equal (for find/remove operations)
        self.assertEqual(entry1, entry2)
        self.assertNotEqual(entry1, entry3)

        # Test comparison with integer (column number)
        self.assertEqual(entry1, 2)
        self.assertNotEqual(entry1, 3)

    def test_matrix_entry_ordering(self):
        """Test MatrixEntry ordering for OrderedLinkedList."""
        entry1 = MatrixEntry(1, 100)
        entry2 = MatrixEntry(2, 200)
        entry3 = MatrixEntry(3, 300)

        # Test less than
        self.assertTrue(entry1 < entry2)
        self.assertTrue(entry2 < entry3)
        self.assertFalse(entry2 < entry1)

        # Test with integers
        self.assertTrue(entry1 < 2)
        self.assertFalse(entry2 < 1)


class TestSparseMatrix(unittest.TestCase):

    def setUp(self):
        """Set up test fixtures before each test method."""
        self.sm = SparseMatrix(3, 4, 0)  # 3x4 matrix with default value 0

    def test_sparse_matrix_creation(self):
        """Test SparseMatrix creation and initialization."""
        sm = SparseMatrix(2, 3, -1)
        self.assertEqual(sm.nrows, 2)
        self.assertEqual(sm.ncols, 3)
        self.assertEqual(sm.default_value, -1)

        # All rows should be empty initially
        for i in range(sm.nrows):
            self.assertEqual(len(sm._get_row_list(i)), 0)

    def test_sparse_matrix_invalid_dimensions(self):
        """Test that invalid dimensions raise ValueError."""
        with self.assertRaises(ValueError):
            SparseMatrix(0, 3, 0)  # Zero rows

        with self.assertRaises(ValueError):
            SparseMatrix(3, 0, 0)  # Zero columns

        with self.assertRaises(ValueError):
            SparseMatrix(-1, 3, 0)  # Negative rows

        with self.assertRaises(ValueError):
            SparseMatrix(3, -1, 0)  # Negative columns

    def test_get_default_value(self):
        """Test getting default value from cells that are never set."""
        # All cells should return default value initially
        for row in range(self.sm.nrows):
            for col in range(self.sm.ncols):
                self.assertEqual(self.sm.get(row, col), 0)

    def test_set_and_get_value(self):
        """Test setting a value and getting it back."""
        # Set a value
        self.sm.set(1, 2, 100)
        self.assertEqual(self.sm.get(1, 2), 100)

        # Set it to a different value
        self.sm.set(1, 2, 200)
        self.assertEqual(self.sm.get(1, 2), 200)

        # Other cells should still be default
        self.assertEqual(self.sm.get(0, 0), 0)
        self.assertEqual(self.sm.get(2, 3), 0)

    def test_set_multiple_values_same_row(self):
        """Test setting values at multiple columns of the same row."""
        # Set multiple values in row 0
        self.sm.set(0, 1, 10)
        self.sm.set(0, 3, 30)
        self.sm.set(0, 0, 5)

        # Verify all values
        self.assertEqual(self.sm.get(0, 0), 5)
        self.assertEqual(self.sm.get(0, 1), 10)
        self.assertEqual(self.sm.get(0, 2), 0)  # Default
        self.assertEqual(self.sm.get(0, 3), 30)

        # Row should have 3 entries
        self.assertEqual(len(self.sm._get_row_list(0)), 3)

    def test_set_default_value_removes_entry(self):
        """Test that setting default value removes the entry."""
        # Set a non-default value
        self.sm.set(1, 1, 50)
        self.assertEqual(len(self.sm._get_row_list(1)), 1)

        # Set it back to default
        self.sm.set(1, 1, 0)
        self.assertEqual(len(self.sm._get_row_list(1)), 0)
        self.assertEqual(self.sm.get(1, 1), 0)

    def test_get_invalid_indices(self):
        """Test that invalid indices raise IndexError for get()."""
        # Invalid row indices
        with self.assertRaises(IndexError):
            self.sm.get(-1, 0)

        with self.assertRaises(IndexError):
            self.sm.get(3, 0)  # Matrix has 3 rows (0, 1, 2)

        # Invalid column indices
        with self.assertRaises(IndexError):
            self.sm.get(0, -1)

        with self.assertRaises(IndexError):
            self.sm.get(0, 4)  # Matrix has 4 columns (0, 1, 2, 3)

    def test_set_invalid_indices(self):
        """Test that invalid indices raise IndexError for set()."""
        # Invalid row indices
        with self.assertRaises(IndexError):
            self.sm.set(-1, 0, 100)

        with self.assertRaises(IndexError):
            self.sm.set(3, 0, 100)

        # Invalid column indices
        with self.assertRaises(IndexError):
            self.sm.set(0, -1, 100)

        with self.assertRaises(IndexError):
            self.sm.set(0, 4, 100)

    def test_get_row_invalid_index(self):
        """Test that get_row() raises IndexError for invalid input immediately."""
        # Should raise IndexError immediately, not when iterating
        with self.assertRaises(IndexError):
            self.sm.get_row(-1)

        with self.assertRaises(IndexError):
            self.sm.get_row(3)  # Matrix has 3 rows (0, 1, 2)

    def test_get_col_invalid_index(self):
        """Test that get_col() raises IndexError for invalid input immediately."""
        # Should raise IndexError immediately, not when iterating
        with self.assertRaises(IndexError):
            self.sm.get_col(-1)

        with self.assertRaises(IndexError):
            self.sm.get_col(4)  # Matrix has 4 columns (0, 1, 2, 3)

    def test_get_row_returns_generator(self):
        """Test that get_row() returns a generator with correct values."""
        # Set some values in row 1
        self.sm.set(1, 0, 10)
        self.sm.set(1, 2, 30)

        # Get row generator
        row_gen = self.sm.get_row(1)

        # Convert to list and verify
        row_values = list(row_gen)
        expected = [10, 0, 30, 0]  # [set, default, set, default]
        self.assertEqual(row_values, expected)

    def test_get_col_returns_generator(self):
        """Test that get_col() returns a generator with correct values."""
        # Set some values in column 1
        self.sm.set(0, 1, 10)
        self.sm.set(2, 1, 30)

        # Get column generator
        col_gen = self.sm.get_col(1)

        # Convert to list and verify
        col_values = list(col_gen)
        expected = [10, 0, 30]  # [set, default, set]
        self.assertEqual(col_values, expected)

    def test_clear_method(self):
        """Test that clear() resets all values to default."""
        # Set some values
        self.sm.set(0, 0, 10)
        self.sm.set(1, 2, 20)
        self.sm.set(2, 3, 30)

        # Verify they're set
        self.assertEqual(self.sm.get(0, 0), 10)
        self.assertEqual(self.sm.get(1, 2), 20)
        self.assertEqual(self.sm.get(2, 3), 30)

        # Clear the matrix
        self.sm.clear()

        # All values should be default now
        for row in range(self.sm.nrows):
            for col in range(self.sm.ncols):
                self.assertEqual(self.sm.get(row, col), 0)

        # All row lists should be empty
        for row in range(self.sm.nrows):
            self.assertEqual(len(self.sm._get_row_list(row)), 0)

    def test_str_representation(self):
        """Test __str__() method."""
        # Create a small matrix for easy testing
        sm = SparseMatrix(2, 3, -1)
        sm.set(0, 1, 100)
        sm.set(1, 0, 50)

        expected = "-1 100 -1\n50 -1 -1"
        self.assertEqual(str(sm), expected)



if __name__ == '__main__':
    unittest.main()