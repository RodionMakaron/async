import asyncio
from asyncio import Task
from typing import Callable, Coroutine, Any


async def await_my_func(f: Callable[..., Coroutine] | Task | Coroutine) -> Any:
    # На вход приходит одна из стадий жизненного цикла корутины, необходимо вернуть результат
    # её выполнения.

    if isinstance(f, Callable):
        result = await f()
        return result
        # YOUR CODE GOES HERE
    elif isinstance(f, Task):
        result = await f
        return result
        # YOUR CODE GOES HERE
    elif isinstance(f, Coroutine):
        result = await asyncio.create_task(f)
        return result
        # YOUR CODE GOES HERE
    else:
        raise ValueError('invalid argument')
