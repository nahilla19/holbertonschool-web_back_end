#!/usr/bin/env python3
"""Run multiple random waits concurrently."""

import asyncio
from typing import List

wait_random = __import__('0-basic_async_syntax').wait_random


async def wait_n(n: int, max_delay: int) -> List[float]:
    """Return the delays from n concurrent waits in completion order."""
    waits = [wait_random(max_delay) for _ in range(n)]
    delays = []
    for wait in asyncio.as_completed(waits):
        delays.append(await wait)
    return delays
