import unittest

from katas.round_robin_load_balancer import RoundRobinLoadBalancer


def make(*servers):
    lb = RoundRobinLoadBalancer()
    for s in servers:
        lb.add_server(s)
    return lb


def route(lb, n):
    return [lb.route_request() for _ in range(n)]


class TestRoundRobinLoadBalancer(unittest.TestCase):
    def test_empty_pool_returns_none(self):
        self.assertIsNone(RoundRobinLoadBalancer().route_request())

    def test_single_server_gets_every_request(self):
        self.assertEqual(route(make("a"), 3), ["a", "a", "a"])

    def test_cycles_in_insertion_order_and_wraps(self):
        self.assertEqual(route(make("a", "b", "c"), 7), ["a", "b", "c", "a", "b", "c", "a"])

    def test_added_server_joins_the_cycle(self):
        lb = make("a", "b")
        self.assertEqual(route(lb, 2), ["a", "b"])
        lb.add_server("c")
        self.assertEqual(route(lb, 4), ["a", "b", "c", "a"])

    def test_duplicate_add_is_ignored(self):
        lb = make("a", "b")
        lb.add_server("a")
        self.assertEqual(route(lb, 4), ["a", "b", "a", "b"])

    def test_remove_server_before_current_position(self):
        lb = make("a", "b", "c")
        route(lb, 2)                       # a, b -> next is c
        lb.remove_server("a")
        self.assertEqual(route(lb, 3), ["c", "b", "c"])

    def test_remove_server_after_current_position(self):
        lb = make("a", "b", "c")
        route(lb, 1)                       # a -> next is b
        lb.remove_server("c")
        self.assertEqual(route(lb, 3), ["b", "a", "b"])

    def test_remove_the_next_server_does_not_skip_anyone(self):
        lb = make("a", "b", "c")
        route(lb, 1)                       # a -> next is b
        lb.remove_server("b")
        self.assertEqual(route(lb, 3), ["c", "a", "c"])

    def test_remove_next_server_when_it_is_last_wraps_to_first(self):
        lb = make("a", "b", "c")
        route(lb, 2)                       # next is c
        lb.remove_server("c")
        self.assertEqual(route(lb, 3), ["a", "b", "a"])

    def test_remove_just_served_server(self):
        lb = make("a", "b", "c")
        route(lb, 2)                       # last served b, next is c
        lb.remove_server("b")
        self.assertEqual(route(lb, 3), ["c", "a", "c"])

    def test_remove_unknown_server_does_nothing(self):
        lb = make("a", "b")
        lb.remove_server("zzz")
        self.assertEqual(route(lb, 3), ["a", "b", "a"])

    def test_remove_all_servers_returns_none(self):
        lb = make("a", "b")
        lb.remove_server("a")
        lb.remove_server("b")
        self.assertIsNone(lb.route_request())

    def test_pool_can_be_refilled_after_being_emptied(self):
        lb = make("a")
        lb.remove_server("a")
        lb.add_server("x")
        self.assertEqual(route(lb, 2), ["x", "x"])

    def test_example_from_docstring(self):
        lb = make("192.168.0.1", "192.168.0.2", "192.168.0.3")
        self.assertEqual(route(lb, 4), ["192.168.0.1", "192.168.0.2", "192.168.0.3", "192.168.0.1"])
        lb.remove_server("192.168.0.2")
        self.assertEqual(route(lb, 2), ["192.168.0.3", "192.168.0.1"])

    def test_load_is_evenly_distributed(self):
        lb = make("a", "b", "c", "d")
        counts = {}
        for s in route(lb, 400):
            counts[s] = counts.get(s, 0) + 1
        self.assertEqual(counts, {"a": 100, "b": 100, "c": 100, "d": 100})


if __name__ == '__main__':
    unittest.main()
