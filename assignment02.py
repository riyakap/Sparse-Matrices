"""
CS3C, Assignment #2, Sparse Matrices
Riya Kapadekar
The goal of this assignment is to implement sparse matrix.
"""

from linkedlist import LinkedList,OrderedLinkedList

class MatrixEntry:
    """
    This represents a single cell in a sparse matrix.
    Each instance will hold column number and the non-default integer value.
    """
    def __init__(self, col, value):
        """
        This is the constructor that initializes the matrix entry.
        """
        self.col = col
        self.value = value


    def __eq__(self, other):
        """
        This is the equality operator.
        It compares entries by column number.
        """
        if isinstance(other, MatrixEntry):
            return self.col == other.col
        elif isinstance(other, int):
            return self.col == other
        return False

    def __lt__(self, other):
        if isinstance(other, MatrixEntry):
            return self.col < other.col
        elif isinstance(other, int):
            return self.col < other
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, MatrixEntry):
            return self.col > other.col
        elif isinstance(other, int):
            return self.col > other
        return NotImplemented

    def __str__(self):
        return f"{self.col}: {self.value}"

class SparseMatrix:
    """
    This represents a sparse matrix using OrderedLinkedList for rows.
    It only stores non-default values to save space.
    """
    def __init__(self, nrows, ncols, default_value):
        """
        This is the initializer, and has 3 parameters:

        If a cell's value is not explicitly set using .set() method (below), getting the value
        for that cell should return this default value. You should not assume the default value
        is always 0.
        :param nrows: the number of rows; 0 or negative value should cause ValueError
        to be raised
        :param ncols: the number of columns; 0 or negative value should cause ValueError
        to be raised
        :param default_value: the default value for all the cells in the matrix
        """
        if nrows <= 0 or ncols <= 0:
            raise ValueError("nrows and ncols must be positive")
        self.nrows = nrows
        self.ncols = ncols
        self.default_value = default_value
        self.rows = []
        for i in range(self.nrows):
            self.rows.append(OrderedLinkedList())

    def clear(self):
        """
        This clears all the values from the matrix and resets it to the default value.
        """
        for row in self.rows:
            for cell in row:
                firstentry = next(iter(row))
                row.remove(firstentry)

    def _validate_indices(self,row,col):
        """
        Validate row and column indices.
        :param row: row index
        :param col: column index
        :return: IndexError if indices are invalid.
        """
        if row<0 or row>=self.nrows:
            raise IndexError(f"row {row} index out of range")
        if col<0 or col>=self.ncols:
            raise IndexError(f"column {col} index out of range")

    def get(self, row, col):
        """
        This gets the value for the cell at row and col.
        row: the row of the cell whose value is to be returned
        col: the column of the cell whose value is to be returned
        It should raise IndexError if row or col are invalid,
        such as a negative integer (unlike Python list which supports negative index),
        or if they are out of bounds. If the cell has not be set,
        it should return the default value; otherwise,
        it should return the value that has been explicitly set.
        This method should not have to iterate through the linked list,
        and should use [Ordered]LinkedList.find().
        """
        self._validate_indices(row,col)
        try:
            entry=self.rows[row].find(col)
            return entry.value
        except KeyError:
            return self.default_value

    def set(self, row, col, new_value):
        """
        This sets the value at a cell. It takes 3 parameters:
        :param row: the row of the cell whose value is to be set
        :param col: the column of the cell whose value is to be set
        :param new_value: the new value for the cell
        It should raise IndexError if row or col are invalid.
        If new_value is the default value, it should remove the correct instance of
        MatrixEntry from the row if it's previously set,
        otherwise it should do nothing (so you must not ever add a MatrixEntry whose value
         is the default value). This method should not have to iterate through the linked list,
         and should use [Ordered]LinkedList.find(), .remove(), and/or .add().
        """
        self._validate_indices(row,col)
        if new_value == self.default_value:
            # Remove the entry if it exists.
            try:
                self.rows[row].remove(col)
            except KeyError:
                pass
        else:
            # Check if it already exists. If so, update it.
            try:
                existing_entry=self.rows[row].find(col)
                existing_entry.value=new_value
            except KeyError:
                # If entry does not exist, create a new one.
                new_entry=MatrixEntry(col,new_value)
                self.rows[row].add(new_entry)

    def get_row(self, row):
        """
        It returns a generator of all values (default or not) in the row specified by row,
        in the correct column order, so that it can be iterated over in, for example,
        a for loop. There are two requirements in addition to correctness:
        Performance requirement: this method should iterate over the [Ordered]LinkedList
        that represents the row only once; using methods like SparseMatrix.get() may not
        satisfy this requirement, because each invocation of SparseMatrix.get() starts
        iterating the [Ordered]LinkedList from the head, so multiple such invocations iterate
        the [Ordered]LinkedList multiple times.
        Memory requirement: the generator should yield one value at a time as necessary,
        and should not fetch and store all values in the row upfront (e.g. in a list)
        then yield from the storage (remember one advantage of generator is small memory footprint).
        Logic: First we will create a list of existing row entries. Then we'll go through each
        column of the matrix. If there is an existing value, then we will take it. If not, we
        will append the default value to the resulting list.
        """
        if row<0 or row>=self.nrows:
            raise IndexError(f"row {row} index out of range")
        # Create the resulting list.
        result = []
        # Get all entries in this row as a list.
        row_entries = []
        for entry in self.rows[row]:
            row_entries.append(entry)
        # Track current positions in list.
        entry_index = 0

        # Go through each column in order.
        for col in range(self.ncols):
            # Check if we have an entry for this column.
            if entry_index < len(row_entries) and row_entries[entry_index].col==col:
                result.append(row_entries[entry_index].value)
                entry_index += 1
            else:
                result.append(self.default_value)

        return result

    def get_col(self, col):
        """
        It returns a generator of all values (default or not) in the column specified by col,
        in the correct row order, so that it can be iterated over in, for example, a for loop.
        Unlike get_row(), there's no performance requirement, and SparseMatrix.get() may be used
        in this method.
        """
        if col<0 or col>=self.ncols:
            raise IndexError(f"col {col} index out of range")
        result = []
        for row in range(self.nrows):
            result.append(self.get(row,col))

        return result

    def _get_row_list(self, row):
        """
        This is a private/protected method that's meant to be used only internally or for testing.
         It should return the [Ordered]LinkedList that represents the row specified by the row
         parameter. It should be one simple line.
        """
        return self.rows[row]

    def __str__(self):
        """
        This method returns the str representation of sparse matrix and
        should include all values in a rectangular matrix format.
        """
        result = []
        for row in range(self.nrows):
            row_values = []
            for col in range(self.ncols):
                row_values.append(str(self.get(row,col)))
            result.append(" ".join(row_values))

        return "\n".join(result)

if __name__ == "__main__":
    sm = SparseMatrix(2, 3, -1)  # Allocate a 2x3 sparse matrix with default value -1
    print(f"original sm:\n{sm}")  # Print the whole matrix
    print(f"{len(sm._get_row_list(0))=}")  # Row 0's linked list should have nothing
    sm.set(0, 1, 100)  # Set row 0 column 1 to 100
    print(f"sm:\n{sm}")  # Print the whole matrix
    print(f"{len(sm._get_row_list(0))=}")  # Row 0's linked list should have 1 entry
    try:
        sm.get_row(10)  # This should immediately raise IndexError
        print("get_row() incorrectly did not raise IndexError")
    except IndexError:
        print("get_row() correctly and immediately raises IndexError")
    print("row 0: ", list(sm.get_row(0)))  # Print list of values in row 0
    print("col 1: ", list(sm.get_col(1)))  # Print list of values in column 1
