"""Bounded planar kinematic trial using the R3 supervisor and synthetic ranging."""
import math
from dataclasses import replace

from .supervisor import Sample, Supervisor


def trial(steps=200, dt=.1, revoke_at=None):
    x, y, heading = 0., 0., 0.
    controller = Supervisor()
    history = []
    for k in range(steps):
        dx, dy = 4.0 - x, 1.0 - y
        bearing = (math.degrees(math.atan2(dy, dx) - heading) + 180) % 360 - 180
        sample = replace(Sample(), distance=math.hypot(dx, dy), bearing=bearing,
                         consent=revoke_at is None or k < revoke_at)
        intent = controller.step(sample)
        x += dt * intent.forward * math.cos(heading)
        y += dt * intent.forward * math.sin(heading)
        heading += dt * math.radians(intent.yaw)
        history.append((k * dt, x, y, intent.mode, sample.distance))
    return history


if __name__ == '__main__':
    import csv
    import sys
    writer = csv.writer(sys.stdout)
    writer.writerow(['time_s', 'x_m', 'y_m', 'mode', 'range_before_step_m'])
    writer.writerows(trial())
