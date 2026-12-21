#!/usr/bin/env python3

import asyncio
import i3ipc.aio

ACTIVE = 1.0
INACTIVE = 0.9

DURATION = 0.1
FPS = 60

i3 = i3ipc.aio.Connection()

tasks = {}
opacities = {}


def ease_out(t):
    return 1 - (1 - t) ** 3


async def animate(container, target):
    con_id = container.id
    start = opacities.get(con_id, target)
    steps = max(1, int(DURATION * FPS))

    try:
        for step in range(1, steps + 1):
            t = ease_out(step / steps)
            opacity = start + (target - start) * t

            await i3.command(
                f"[con_id={con_id}] opacity set {opacity:.3f}"
            )

            opacities[con_id] = opacity
            await asyncio.sleep(DURATION / steps)

    except asyncio.CancelledError:
        raise


async def on_focus(i3, event):
    con_id = event.container.id

    tree = await i3.get_tree()

    # Cancel existing animation for the newly focused window.
    task = tasks.get(con_id)
    if task and not task.done():
        task.cancel()

    # Animate previously tracked windows towards inactive.
    for node_id in list(opacities):
        if node_id == con_id:
            continue

        node = tree.find_by_id(node_id)

        if node:
            task = tasks.get(node_id)
            if task and not task.done():
                task.cancel()

            tasks[node_id] = asyncio.create_task(
                animate(node, INACTIVE)
            )

    # Animate newly focused window towards active.
    tasks[con_id] = asyncio.create_task(
        animate(event.container, ACTIVE)
    )

async def main():
    i3.on("window::focus", on_focus)

    await i3.connect()
    await i3.main()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
