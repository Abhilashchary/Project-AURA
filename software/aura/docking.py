"""R5 desk dock state model; no actuators, charging circuits or vehicle control."""
from dataclasses import dataclass
from math import isfinite
@dataclass(frozen=True)
class DockInput:
    requested: bool=False
    marker_age: float=0
    marker_confidence: float=1
    aligned: bool=False
    landed: bool=False
    disarmed: bool=False
    contact_ok: bool=False
    temperature_c: float=25
    charger_ready: bool=False
    battery_full: bool=False
    fault: bool=False

def decision(s:DockInput):
    if s.fault or not isfinite(s.temperature_c) or not 10<=s.temperature_c<=40: return 'ISOLATE'
    if not s.requested: return 'IDLE'
    if s.landed:
        if not (s.disarmed and s.contact_ok and s.charger_ready): return 'WAIT_INTERLOCKS'
        return 'COMPLETE' if s.battery_full else 'CHARGE_PERMISSION_SIM'
    if not all(isfinite(v) for v in (s.marker_age,s.marker_confidence)) or not 0<=s.marker_age<=.25 or not .9<=s.marker_confidence<=1: return 'HOLD'
    return 'LANDING_REQUEST_SIM' if s.aligned else 'ALIGN_SIM'
