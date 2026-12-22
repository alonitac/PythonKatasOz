import unittest

from katas.circular_buffer import CircularBuffer


class TestCircularBuffer(unittest.TestCase):
    def test_new_buffer_is_empty_and_not_full(self):
        buf = CircularBuffer(3)
        self.assertTrue(buf.is_empty())
        self.assertFalse(buf.is_full())

    def test_get_on_empty_buffer_returns_minus_one(self):
        self.assertEqual(CircularBuffer(3).get(), -1)

    def test_get_returns_oldest_first(self):
        buf = CircularBuffer(3)
        for v in (1, 2, 3):
            buf.add(v)
        self.assertEqual([buf.get(), buf.get(), buf.get()], [1, 2, 3])

    def test_get_removes_the_element(self):
        buf = CircularBuffer(3)
        buf.add(1)
        buf.get()
        self.assertTrue(buf.is_empty())
        self.assertEqual(buf.get(), -1)

    def test_is_full_when_capacity_reached(self):
        buf = CircularBuffer(2)
        buf.add(1)
        self.assertFalse(buf.is_full())
        buf.add(2)
        self.assertTrue(buf.is_full())
        self.assertFalse(buf.is_empty())

    def test_get_makes_room_again(self):
        buf = CircularBuffer(2)
        buf.add(1)
        buf.add(2)
        buf.get()
        self.assertFalse(buf.is_full())

    def test_adding_to_full_buffer_overwrites_oldest(self):
        buf = CircularBuffer(3)
        for v in (1, 2, 3, 4, 5):
            buf.add(v)
        self.assertTrue(buf.is_full())
        self.assertEqual([buf.get(), buf.get(), buf.get()], [3, 4, 5])
        self.assertTrue(buf.is_empty())

    def test_example_from_docstring(self):
        buf = CircularBuffer(3)
        for v in (1, 2, 3):
            buf.add(v)
        self.assertEqual(buf.get(), 1)
        buf.add(4)
        self.assertEqual(buf.get(), 2)
        buf.add(5)
        self.assertTrue(buf.is_full())

    def test_wraps_around_many_times(self):
        buf = CircularBuffer(3)
        for i in range(100):
            buf.add(i)
            self.assertEqual(buf.get(), i)
        self.assertTrue(buf.is_empty())

    def test_capacity_one(self):
        buf = CircularBuffer(1)
        buf.add("a")
        self.assertTrue(buf.is_full())
        buf.add("b")
        self.assertEqual(buf.get(), "b")
        self.assertTrue(buf.is_empty())

    def test_stores_falsy_values(self):
        buf = CircularBuffer(3)
        buf.add(0)
        buf.add(None)
        self.assertFalse(buf.is_empty())
        self.assertEqual(buf.get(), 0)
        self.assertIsNone(buf.get())

    def test_overwrite_after_partial_drain_keeps_order(self):
        buf = CircularBuffer(3)
        for v in (1, 2, 3):
            buf.add(v)
        buf.get()          # [2, 3]
        buf.add(4)         # [2, 3, 4]
        buf.add(5)         # full -> overwrites 2 -> [3, 4, 5]
        self.assertEqual([buf.get(), buf.get(), buf.get()], [3, 4, 5])

    def test_does_not_grow_beyond_capacity(self):
        buf = CircularBuffer(4)
        for i in range(1000):
            buf.add(i)
        items = []
        while not buf.is_empty():
            items.append(buf.get())
        self.assertEqual(items, [996, 997, 998, 999])


if __name__ == '__main__':
    unittest.main()
