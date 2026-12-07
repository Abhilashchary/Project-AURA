"""Deterministic 2D kinematic model, not a dynamics or safety validation simulator."""
from dataclasses import dataclass,asdict
import math
from .control import Observation,policy
@dataclass
class World:
    x:float=0; y:float=0; heading:float=0; tx:float=3; ty:float=0
    battery:float=100; enabled:bool=False; visible:bool=True; link:bool=True; estimator:bool=True
    obstacle:float=5; elapsed:float=0; landed:bool=False
    def step(self,dt=.1):
        if not 0<dt<=.2: raise ValueError('step must be in (0,.2]')
        dx,dy=self.tx-self.x,self.ty-self.y
        bearing=(math.degrees(math.atan2(dy,dx))-self.heading+180)%360-180
        c=policy(Observation(self.enabled and not self.landed,7,0 if self.visible else 99,max(.001,math.hypot(dx,dy)),bearing,self.obstacle,self.battery,self.estimator,self.link))
        if c.mode=='LAND_REQUEST':self.landed=True
        self.heading=(self.heading+c.yaw_dps*dt+180)%360-180
        self.x+=math.cos(math.radians(self.heading))*c.forward_mps*dt
        self.y+=math.sin(math.radians(self.heading))*c.forward_mps*dt
        self.elapsed+=dt
        self.battery=max(0,self.battery-(.12 if self.enabled and not self.landed else 0)*dt)
        return {'world':asdict(self),'command':asdict(c),'range_m':math.hypot(self.tx-self.x,self.ty-self.y)}
