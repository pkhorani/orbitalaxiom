"""Compare a numerical two-body trajectory with a circular reference orbit."""

import json
import math
from pathlib import Path


def derivative(state, mu):
    x, y, vx, vy = state
    scale = -mu / math.hypot(x, y) ** 3
    return vx, vy, scale * x, scale * y


def offset(state, slope, step):
    return tuple(value + step * rate for value, rate in zip(state, slope))


def rk4_step(state, step, mu):
    first = derivative(state, mu)
    second = derivative(offset(state, first, step / 2), mu)
    third = derivative(offset(state, second, step / 2), mu)
    fourth = derivative(offset(state, third, step), mu)
    return tuple(
        value + step * (start + 2 * mid1 + 2 * mid2 + end) / 6
        for value, start, mid1, mid2, end in zip(state, first, second, third, fourth)
    )


def main():
    case_path = Path(__file__).with_name("cases") / "circular_orbit.json"
    case = json.loads(case_path.read_text(encoding="utf-8"))
    mu, radius = case["mu"], case["radius"]
    speed = math.sqrt(mu / radius)
    steps = case["steps_per_period"]
    step = math.tau * radius / (speed * steps)
    state = (radius, 0.0, 0.0, speed)
    position_error = velocity_error = 0.0

    for sample in range(steps + 1):
        angle = math.tau * sample / steps
        cosine, sine = math.cos(angle), math.sin(angle)
        x, y, vx, vy = state
        if not all(map(math.isfinite, state)):
            print(f"{case['id']}: FAIL (non-finite state at sample {sample})")
            return 1
        position_error = max(
            position_error, math.hypot(x - radius * cosine, y - radius * sine)
        )
        velocity_error = max(
            velocity_error, math.hypot(vx + speed * sine, vy - speed * cosine)
        )
        if sample < steps:
            state = rk4_step(state, step, mu)

    position_limit = case["position_atol"]
    velocity_limit = case["velocity_atol"]
    passed = position_error <= position_limit and velocity_error <= velocity_limit
    print(f"{case['id']}: {'PASS' if passed else 'FAIL'} ({steps + 1} samples)")
    print(f"  Maximum position error: {position_error:.3e} (limit {position_limit:.3e})")
    print(f"  Maximum velocity error: {velocity_error:.3e} (limit {velocity_limit:.3e})")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
