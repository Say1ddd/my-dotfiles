#!/usr/bin/env python3

import asyncio
import i3ipc.aio

i3 = i3ipc.aio.Connection()

ON_FOCUSED = """
serpantinum config set dock.smartAutohide false
sleep 0.3
serpantinum config set wallpaperTransition.mode 'custom'
serpantinum config set wallpaperTransition.effects.clock.duration 5000
serpantinum config set wallpaperCarousel.interval 10
serpantinum config set bar.autohide false
serpantinum config set bar.modules.center '["focus"]'
serpantinum config set bar.modules.left '[ \
        "left", \
        [ \
          "workspaces", \
          "timedate", \
          "info", \
          "weather" \
        ], \
        "media", \
	"vis" \
      ]'
serpantinum config set bar.modules.right '[ \
        [ \
          "tray", \
          "kb", \
          "mic" \
        ], \
        "wellbeing", \
        [ \
          "wifi", \
          "bt", \
          "vol", \
          "bat" \
        ] \
      ]'
"""

ON_EMPTY = """
serpantinum config set wallpaperTransition.mode 'random'
serpantinum config set wallpaperTransition.effects.clock.duration 2000
serpantinum config set wallpaperCarousel.interval 180
serpantinum config set bar.autohide true
serpantinum config set bar.modules.center '[]'
serpantinum config set bar.modules.left '[ \
        "left", \
        [ \
          "workspaces", \
          "timedate", \
          "info", \
          "weather" \
        ], \
        "media" \
      ]'
serpantinum config set bar.modules.right '[ \
        "vis", \
        [ \
          "tray", \
          "kb", \
          "mic" \
        ], \
        "wellbeing", \
        [ \
          "wifi", \
          "bt",  \
          "vol", \
          "bat" \
        ] \
      ]'
sleep 0.5
serpantinum config set dock.smartAutohide true
"""


desired_state = None
applied_state = None
transition_task = None


async def apply_pending_states():
    global applied_state

    while applied_state != desired_state:
        target_state = desired_state

        script = ON_FOCUSED if target_state else ON_EMPTY

        process = await asyncio.create_subprocess_shell(script)
        returncode = await process.wait()

        if returncode != 0:
            print(f"Transition failed: {'FOCUSED' if target_state else 'EMPTY'} (exit {returncode})")

        applied_state = target_state


async def get_focus_state():
    tree = await i3.get_tree()

    focused = tree.find_focused()

    # No focused application window.
    if focused is None or focused.type != "con":
        return False

    return True


async def check_state():
    global desired_state, transition_task

    current_state = await get_focus_state()

    if current_state == desired_state:
        return

    desired_state = current_state

    if transition_task is None or transition_task.done():
        transition_task = asyncio.create_task(apply_pending_states())


async def on_focus(i3, event):
    await check_state()


async def main():
    i3.on("window::focus", on_focus)
    i3.on("window::close", on_focus)
    i3.on("workspace::focus", on_focus)

    await i3.connect()

    await check_state()
    await i3.main()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
