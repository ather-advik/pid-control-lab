import math
class PID:
 def __init__(self,kp,ki,kd,low,high):
  if not all(math.isfinite(v) for v in (kp,ki,kd,low,high)) or min(kp,ki,kd)<0 or low>=high: raise ValueError("invalid gains or output bounds")
  self.kp,self.ki,self.kd,self.low,self.high=kp,ki,kd,low,high;self.integral=0.;self.previous=None
 def update(self,setpoint,measurement,dt):
  if not all(math.isfinite(v) for v in (setpoint,measurement,dt)) or dt<=0: raise ValueError("finite inputs and positive dt required")
  error=setpoint-measurement; derivative=0 if self.previous is None else (error-self.previous)/dt
  candidate=self.integral+error*dt; raw=self.kp*error+self.ki*candidate+self.kd*derivative
  output=max(self.low,min(self.high,raw))
  if raw==output or (raw>self.high and error<0) or (raw<self.low and error>0): self.integral=candidate
  self.previous=error
  return output
