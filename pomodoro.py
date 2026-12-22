#!/usr/bin/env python3
"""A simple Pomodoro focus timer: 25 min work, 5 min break."""
import sys
import time


def schedule(cycles: int, work_min: int = 25, break_min: int = 5) -> list[tuple[str, int]]:
    """Return the (phase, minutes) plan without actually waiting."""
    plan = []
    for i in range(cycles):
        plan.append(("work", work_min))
        if i < cycles - 1:
            plan.append(("break", break_min))
    return plan


if __name__ == "__main__":
    cycles = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    for phase, minutes in schedule(cycles):
        print(f"{phase}: {minutes} min (Ctrl+C to stop)")
        try:
            time.sleep(minutes * 60)
        except KeyboardInterrupt:
            print("\nStopped.")
            break
        print(f"Done with {phase}.")
