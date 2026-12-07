"""Independent, deterministic follow policy. Simulation/bench only."""
from dataclasses import dataclass
import math
@dataclass(frozen=True)
class Observation:
    enabled: bool=False
    target_id: int=7
    target_age_s: float=0
    range_m: float=2
    bearing_deg: float=0
    obstacle_m: float=5
    battery_pct: float=100
    estimator_ok: bool=True
    link_ok: bool=True
@dataclass(frozen=True)
class Command:
    mode: str
    forward_mps: float=0
    yaw_dps: float=0
    reason: str=''
def clip(x,lo,hi):return max(lo,min(hi,x))
def policy(o:Observation)->Command:
    vals=(o.target_age_s,o.range_m,o.bearing_deg,o.obstacle_m,o.battery_pct)
    if not all(math.isfinite(v) for v in vals) or not (0<=o.battery_pct<=100 and o.target_age_s>=0 and o.range_m>0 and o.obstacle_m>=0):return Command('HOLD',reason='invalid observation')
    if not o.link_ok or not o.estimator_ok or o.battery_pct<=20:return Command('LAND_REQUEST',reason='link, estimator or battery fault')
    if not o.enabled:return Command('HOLD',reason='operator disabled')
    if o.target_id!=7 or o.target_age_s>.35 or o.range_m>5:return Command('HOLD',reason='target unavailable')
    if o.obstacle_m<1.0 or o.range_m<1.25:return Command('HOLD',reason='clearance violation')
    # No reverse movement; no translation until sufficiently aligned.
    yaw=clip(.8*o.bearing_deg,-25,25)
    forward=0 if abs(o.bearing_deg)>20 or o.range_m<=2.1 else clip(.55*(o.range_m-2),0,.35)
    return Command('FOLLOW',forward,yaw,'valid target')
