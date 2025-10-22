"""
CS3C, Assignment #2, Sparse Matrices
Riya Kapadekar

Test LinkedList.__setitem__()
"""

import unittest
from linkedlist import LinkedList

class TestLinkedList(unittest.TestCase):
    def setUp(self):
        self.ll = LinkedList([1,2,3,4,5])

    def test_setitem_valid_index(self):
        # Test set item at a valid index.
        self.ll[0] = 10
        self.assertEqual(self.ll[0], 10)

        # Test set item in the middle.
        self.ll[2] = 30
        self.assertEqual(self.ll[2], 30)

        # Test set item at the end.
        self.ll[4] = 50
        self.assertEqual(self.ll[4], 50)

        # Test that other elements are unchanged.
        self.assertEqual(self.ll[1], 2)
        self.assertEqual(self.ll[3], 4)

    def test_setitem_invalid_index(self):
        with self.assertRaises(ValueError):
            self.ll[-1] = 100

    def test_index_too_large(self):
        with self.assertRaises(ValueError):
            self.ll[6] = 100

    def test_invalid_index_type(self):
        with self.assertRaises(TypeError):
            self.ll["4"] = 100
    
