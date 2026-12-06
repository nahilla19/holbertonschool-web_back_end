#!/usr/bin/env python3
"""Collect random numbers from an asynchronous generator."""

from typing import List

async_generator = __import__('0-async_generator').async_generator


async def async_comprehension() -> List[float]:
    """Return the ten random floats produced by the async generator."""
    return [number async for number in async_generator()]
