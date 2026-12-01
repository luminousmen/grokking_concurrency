#!/usr/bin/env python3.9
"""This module implements a simple burger ordering system using futures to
handle callbacks."""

# Allow forward references in type hints (Python>=3.7)
from __future__ import annotations

import typing as T
from collections import deque
from random import randint

Result = T.Any
Burger = Result
Coroutine = T.Callable[[], 'Future']


class Future:
    """A simple class representing a future result of an operation."""

    def __init__(self) -> None:
        self.done = False
        self.coroutine = None
        self.result = None

    def set_coroutine(self, coroutine: Coroutine) -> None:
        self.coroutine = coroutine

    def set_result(self, result: Result) -> None:
        """Set the result of the operation."""
        self.done = True
        self.result = result

    def __next__(self) -> Coroutine:
        """Return the task that needs to be completed before a future is done."""
        if not self.done:
            return self.coroutine
        raise StopIteration


class EventLoop:
    def __init__(self) -> None:
        self.tasks: T.Deque[Coroutine] = deque()

    def add_coroutine(self, coroutine: Coroutine) -> None:
        """ Add a task to the queue. """
        self.tasks.append(coroutine)

    def run_coroutine(self, task: T.Callable) -> None:
        future = task()
        try:
            task = next(future)
            if not future.done:
                self.add_coroutine(task)
        except StopIteration:
            return

    def run_forever(self) -> None:
        """ Run the loop until no more tasks exist in the queue. """
        while self.tasks:
            self.run_coroutine(self.tasks.popleft())


def cook(on_done: T.Callable[[Burger], Future]) -> Future:
    """Simulate cooking a burger."""
    burger: str = f"Burger #{randint(1, 10)}"
    print(f"{burger} is cooked!")
    return on_done(burger)


def cashier(burger: Burger, on_done: T.Callable[[Burger], Future]) -> Future:
    """Simulate cashier"""
    print(f"{burger} is ready for pick up!")
    return on_done(burger)


def order_burger() -> Future:
    """Places an order for a burger."""
    order = Future()

    def on_cook_done(burger: Burger) -> Future:
        cashier(burger, on_cashier_done)
        return order

    def on_cashier_done(burger: Burger) -> Future:
        print(f"{burger}? That's me! Mmmmmm!")
        order.set_result(burger)
        return order

    order.set_coroutine(lambda: cook(on_cook_done))
    return order


if __name__ == "__main__":
    event_loop = EventLoop()
    for _ in range(3):
        event_loop.add_coroutine(order_burger)
    event_loop.run_forever()
