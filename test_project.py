import unittest
from controller import PID
class PIDTests(unittest.TestCase):
 def test_proportional_response(self): self.assertEqual(PID(2,0,0,-10,10).update(3,1,1),4)
 def test_output_saturation(self): self.assertEqual(PID(5,0,0,-2,2).update(10,0,1),2)
 def test_conditional_integration_holds_when_winding_up(self):
  c=PID(1,1,0,-1,1);c.update(10,0,1);self.assertEqual(c.integral,0)
 def test_first_derivative_is_zero(self): self.assertEqual(PID(0,0,1,-10,10).update(2,0,.1),0)
 def test_positive_dt_required(self):
  with self.assertRaises(ValueError): PID(1,0,0,-1,1).update(1,0,0)
