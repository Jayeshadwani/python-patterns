import asyncio
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor


def fetch_all_threaded(func, items, workers=8):
    """Apply func to every item using a thread pool. Return results in input order."""
    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(func, items))
        return results


async def _fake_fetch(x):
    await asyncio.sleep(0.05)
    return x * 2


async def fetch_all_async(items):
    """Coroutine. Concurrently await a 0.05s fake fetch per item. Returns [item * 2] in order."""
    return await asyncio.gather(*(_fake_fetch(x) for x in items))


def locked_counter(n_threads, n_increments):
    """Start n_threads threads that each increment a shared counter n_increments times under a lock. Return the final total."""

    total = 0
    lock = threading.Lock()

    def work():
        nonlocal total
        for _ in range(n_increments):
            with lock:
                total += 1

    threads = [threading.Thread(target=work) for _ in range(n_threads)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    return total


def square(x):
    return x * x


def square_all_parallel(numbers, workers=2):
    """Square each number using a process pool. Returns a list in order."""
    with ProcessPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(square, numbers))
