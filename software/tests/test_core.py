import unittest,tempfile,pathlib,math,os
from unittest.mock import patch
from aura.assistant import Assistant,calc
from aura.control import Observation,policy
from aura.sim import World
class TestAssistant(unittest.TestCase):
    def test_calc(self):self.assertEqual(calc('12*7+2'),86)
    def test_reject_code(self):
        with self.assertRaises(ValueError):calc('__import__("os")')
    def test_large_result(self):
        with self.assertRaises(ValueError):calc('1000000000000*2')
    def test_notes(self):
        with tempfile.TemporaryDirectory() as d:
            a=Assistant(pathlib.Path(d)/'notes.json');a.ask('note hello');self.assertEqual(a.ask('show notes')['reply'],'hello');a.ask('clear notes');self.assertEqual(a.ask('show notes')['reply'],'No notes saved.')
    def test_demo(self):
        with patch.dict(os.environ,{'AURA_MODEL':''}):self.assertEqual(Assistant().ask('hello')['backend'],'demo')
class TestControl(unittest.TestCase):
    def test_disabled(self):self.assertEqual(policy(Observation()).mode,'HOLD')
    def test_speed(self):self.assertEqual(policy(Observation(enabled=True,range_m=4)).forward_mps,.35)
    def test_turn(self):self.assertEqual(policy(Observation(enabled=True,range_m=3,bearing_deg=45)).forward_mps,0)
    def test_stale(self):self.assertEqual(policy(Observation(enabled=True,target_age_s=.4)).mode,'HOLD')
    def test_wrong_id(self):self.assertEqual(policy(Observation(enabled=True,target_id=3)).mode,'HOLD')
    def test_obstacle(self):self.assertEqual(policy(Observation(enabled=True,obstacle_m=.5)).mode,'HOLD')
    def test_near(self):self.assertEqual(policy(Observation(enabled=True,range_m=1)).mode,'HOLD')
    def test_low_battery(self):self.assertEqual(policy(Observation(enabled=True,battery_pct=20)).mode,'LAND_REQUEST')
    def test_link(self):self.assertEqual(policy(Observation(enabled=True,link_ok=False)).mode,'LAND_REQUEST')
    def test_estimator(self):self.assertEqual(policy(Observation(enabled=True,estimator_ok=False)).mode,'LAND_REQUEST')
    def test_nan(self):self.assertEqual(policy(Observation(range_m=math.nan)).mode,'HOLD')
    def test_sim(self):
        w=World(enabled=True)
        for _ in range(100):s=w.step()
        self.assertGreaterEqual(s['range_m'],2.0);self.assertLess(s['range_m'],2.12)
    def test_latch(self):
        w=World(enabled=True,link=False);w.step();w.link=True;self.assertEqual(w.step()['command']['mode'],'HOLD')
if __name__=='__main__':unittest.main()
