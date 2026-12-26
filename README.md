# pid-control-lab

A small discrete PID controller for exploring bounded control behavior. `PID.update` accepts a setpoint, measurement, and elapsed time; the returned command is clamped to configured bounds. Conditional integration prevents the integral term from growing further while saturation would drive it in the same direction.

## Example

```python
from controller import PID

controller = PID(kp=1.2, ki=0.1, kd=0.02, low=-1.0, high=1.0)
command = controller.update(setpoint=5.0, measurement=2.0, dt=0.02)
print(command)
```

Run `python -m unittest -v test_project.py` from the repository root. The tests exercise proportional response, saturation, anti-windup behavior, first-step derivative handling, and invalid time steps.

This is a basic discrete controller: it has no derivative filtering, bumpless transfer, actuator model, or stability guarantee. Gains and units must be chosen for the actual plant; do not connect it to physical equipment without independent engineering review and safeguards.

AI assistance contributed to parts of the implementation and documentation. Treat this as a learning and simulation aid, not a validated hardware controller. See [LICENSE](LICENSE).
