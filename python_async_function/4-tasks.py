#!/usr/bin/env python3
"""Run multiple random wait tasks concurrently."""

import asyncio
from typing import List

task_wait_random = __import__('3-tasks').task_wait_random


async def task_wait_n(n: int, max_delay: int) -> List[float]:
    """Return delays from n concurrent tasks in completion order."""
    waits = [task_wait_random(max_delay) for _ in range(n)]
    delays = []
    for wait in asyncio.as_completed(waits):
        delays.append(await wait)
    return delays
