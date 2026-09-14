import unittest

from observer import Observer, Order, OrderStatus


class TrackingObserver(Observer):

    def __init__(self) -> None:
        self.received: list[OrderStatus] = []

    def update(self, status: OrderStatus) -> None:
        self.received.append(status)


class ObserverTest(unittest.TestCase):

    def test_attached_observer_receives_update(self):
        order = Order()
        obs = TrackingObserver()
        order.attach(obs)
        order.set_status(OrderStatus.BEZAHLT)
        self.assertEqual(1, len(obs.received))
        self.assertEqual(OrderStatus.BEZAHLT, obs.received[0])

    def test_all_attached_observers_receive_update(self):
        order = Order()
        obs1 = TrackingObserver()
        obs2 = TrackingObserver()
        order.attach(obs1)
        order.attach(obs2)
        order.set_status(OrderStatus.BEZAHLT)
        self.assertEqual(1, len(obs1.received))
        self.assertEqual(1, len(obs2.received))

    def test_detached_observer_stops_receiving_updates(self):
        order = Order()
        obs = TrackingObserver()
        order.attach(obs)
        order.set_status(OrderStatus.BEZAHLT)
        order.detach(obs)
        order.set_status(OrderStatus.VERSANDT)
        self.assertEqual(1, len(obs.received),
                         "Nach detach() darf kein weiteres Update ankommen")

    def test_get_status_returns_current_status(self):
        order = Order()
        order.attach(TrackingObserver())
        order.set_status(OrderStatus.GELIEFERT)
        self.assertEqual(OrderStatus.GELIEFERT, order.get_status())


if __name__ == "__main__":
    unittest.main()
