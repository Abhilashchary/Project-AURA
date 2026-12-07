"""R3 simulated navigation safety supervisor. No motor or network interface."""
from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True)
class Sample:
    enabled: bool = True
    consent: bool = True
    target_id: int = 7
    age: float = 0.0
    distance: float = 2.5
    bearing: float = 0.0
    front: float = 3.0
    left: float = 3.0
    right: float = 3.0
    rear: float = 3.0
    above: float = 3.0
    below: float = 1.2
    sensor_age: float = 0.0
    battery: float = 100.0
    link: bool = True
    pose: bool = True
    pilot_stop: bool = False
    inside_zone: bool = True
    landing_clear: bool = True

@dataclass(frozen=True)
class Intent:
    mode: str
    forward: float = 0.0
    yaw: float = 0.0
    reason: str = ''

class Supervisor:
    def __init__(self): self.latched = False
    def reset_on_ground(self, *, disarmed: bool, operator_confirmed: bool):
        if not (disarmed and operator_confirmed): raise ValueError('Explicit ground reset required')
        self.latched = False
    def step(self,s:Sample):
        def stop(reason): return Intent('HOLD',reason=reason)
        def emergency(reason):
            self.latched=True
            return Intent('PILOT_HANDOFF',reason=reason)
        if self.latched: return Intent('PILOT_HANDOFF',reason='latched fault')
        if s.pilot_stop: return emergency('pilot stop')
        if not s.pose or not s.link or not s.inside_zone: return emergency('navigation/link/zone fault')
        vals=(s.age,s.distance,s.bearing,s.front,s.left,s.right,s.rear,s.above,s.below,s.sensor_age,s.battery)
        if not all(isinstance(v,(int,float)) and isfinite(v) for v in vals): return emergency('invalid telemetry')
        if min(s.age,s.sensor_age,s.front,s.left,s.right,s.rear,s.above,s.below)<0 or s.distance<=0 or not 0<=s.battery<=100: return emergency('invalid telemetry bounds')
        if s.sensor_age>.25: return emergency('stale obstacle telemetry')
        if s.battery<=20:
            self.latched=True
            return Intent('LAND_REQUEST' if s.landing_clear else 'PILOT_HANDOFF',reason='battery reserve')
        if not (s.enabled and s.consent): return stop('disabled or consent withdrawn')
        if s.target_id!=7 or s.age>.35 or s.distance>5: return stop('unavailable authorized target')
        if min(s.front,s.left,s.right,s.rear,s.above)<1 or s.below<.5 or s.distance<1.25: return stop('clearance violation')
        yaw=max(-25,min(25,.8*s.bearing))
        forward=0 if abs(s.bearing)>20 or s.distance<=2.1 else min(.35,.55*(s.distance-2))
        return Intent('FOLLOW',forward,yaw,'simulation only')
