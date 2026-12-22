"""A fixed-size circular (ring) buffer."""


class CircularBuffer:
    """
    Design a circular buffer (ring buffer) that works like a queue with a fixed capacity.

    Every operation must run in constant time, O(1).
    When the buffer is full, adding a new element overwrites the oldest element.
    get() removes and returns the oldest element (first in, first out).
    """

    def __init__(self, capacity):
        """
        Initializes the circular buffer with a fixed capacity.

        Args:
            capacity: the maximum number of elements the buffer can hold (>= 1)
        """
        raise NotImplementedError("Constructor not implemented.")

    def add(self, val):
        """
        Adds an element to the buffer. If the buffer is full, the oldest element is overwritten.

        Args:
            val: the value to add
        """
        raise NotImplementedError("add not implemented.")

    def get(self):
        """
        Removes and returns the oldest element from the buffer.

        Returns:
            the oldest element, or -1 if the buffer is empty
        """
        raise NotImplementedError("get not implemented.")

    def is_full(self):
        """
        Returns:
            True if the buffer holds `capacity` elements, False otherwise
        """
        raise NotImplementedError("is_full not implemented.")

    def is_empty(self):
        """
        Returns:
            True if the buffer holds no elements, False otherwise
        """
        raise NotImplementedError("is_empty not implemented.")


if __name__ == '__main__':
    buffer = CircularBuffer(3)

    buffer.add(1)
    buffer.add(2)
    buffer.add(3)
    print(buffer.get())  # 1
    buffer.add(4)
    print(buffer.get())  # 2
    buffer.add(5)
    print(buffer.is_full())  # True
