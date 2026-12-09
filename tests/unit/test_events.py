def test_exact_and_wildcard_subscribers(event_bus):
    received = []
    event_bus.subscribe("job.done", received.append)
    event_bus.subscribe("*", received.append)
    event = event_bus.emit("job.done", count=3)
    assert event.name == "job.done"
    assert event.payload == {"count": 3}
    assert received == [event, event]


def test_unsubscribe_is_idempotent(event_bus):
    received = []
    unsubscribe = event_bus.subscribe("tick", received.append)
    unsubscribe()
    unsubscribe()
    event_bus.emit("tick")
    assert received == []
    assert event_bus.listener_count() == 0
