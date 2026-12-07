import unittest
from dataclasses import replace
from aura.supervisor import Sample,Supervisor
from aura.docking import DockInput,decision
from aura.tasks import summarize_text,table_stats,draft_email
class Navigation(unittest.TestCase):
    def test_nominal(self): self.assertEqual(Supervisor().step(Sample()).mode,'FOLLOW')
    def test_no_consent(self): self.assertEqual(Supervisor().step(Sample(consent=False)).forward,0)
    def test_stale(self): self.assertEqual(Supervisor().step(Sample(age=.5)).mode,'HOLD')
    def test_all_clearances(self):
        for k in ('front','left','right','rear','above','below'):
            with self.subTest(k=k): self.assertEqual(Supervisor().step(replace(Sample(),**{k:.1})).mode,'HOLD')
    def test_wrong_id(self): self.assertEqual(Supervisor().step(Sample(target_id=8)).mode,'HOLD')
    def test_latching(self):
        s=Supervisor(); self.assertEqual(s.step(Sample(link=False)).mode,'PILOT_HANDOFF'); self.assertEqual(s.step(Sample()).mode,'PILOT_HANDOFF')
        with self.assertRaises(ValueError): s.reset_on_ground(disarmed=False,operator_confirmed=True)
        s.reset_on_ground(disarmed=True,operator_confirmed=True);self.assertEqual(s.step(Sample()).mode,'FOLLOW')
    def test_bad_data(self): self.assertEqual(Supervisor().step(Sample(front=float('nan'))).mode,'PILOT_HANDOFF')
    def test_sensor_stale(self): self.assertEqual(Supervisor().step(Sample(sensor_age=.3)).mode,'PILOT_HANDOFF')
    def test_battery(self): self.assertEqual(Supervisor().step(Sample(battery=19)).mode,'LAND_REQUEST')
    def test_landing_blocked(self): self.assertEqual(Supervisor().step(Sample(battery=19,landing_clear=False)).mode,'PILOT_HANDOFF')
    def test_bounds(self): self.assertLessEqual(Supervisor().step(Sample(distance=4)).forward,.35)
    def test_turn(self): self.assertEqual(Supervisor().step(Sample(bearing=90)).forward,0)
    def test_zone(self): self.assertEqual(Supervisor().step(Sample(inside_zone=False)).mode,'PILOT_HANDOFF')
    def test_stop(self): self.assertEqual(Supervisor().step(Sample(pilot_stop=True)).mode,'PILOT_HANDOFF')
class Dock(unittest.TestCase):
    def test_idle(self): self.assertEqual(decision(DockInput()),'IDLE')
    def test_hot(self): self.assertEqual(decision(DockInput(temperature_c=50)),'ISOLATE')
    def test_marker(self): self.assertEqual(decision(DockInput(requested=True,marker_age=.4)),'HOLD')
    def test_align(self): self.assertEqual(decision(DockInput(requested=True)),'ALIGN_SIM')
    def test_land(self): self.assertEqual(decision(DockInput(requested=True,aligned=True)),'LANDING_REQUEST_SIM')
    def test_no_charge_armed(self): self.assertEqual(decision(DockInput(requested=True,landed=True,contact_ok=True,charger_ready=True)),'WAIT_INTERLOCKS')
    def test_charge(self): self.assertEqual(decision(DockInput(requested=True,landed=True,disarmed=True,contact_ok=True,charger_ready=True)),'CHARGE_PERMISSION_SIM')
    def test_full(self): self.assertEqual(decision(DockInput(requested=True,landed=True,disarmed=True,contact_ok=True,charger_ready=True,battery_full=True)),'COMPLETE')
class Tasks(unittest.TestCase):
    def test_extract(self): self.assertEqual(summarize_text('One. Two. Three.',2),'One. Two.')
    def test_stats(self): self.assertEqual(table_stats('x\n1\n3','x')['mean'],2)
    def test_bad_stats(self):
        with self.assertRaises(ValueError): table_stats('x\nnan','x')
    def test_email(self): self.assertIn('Subject: Test',draft_email('Test',['Hi']))
    def test_injection(self):
        with self.assertRaises(ValueError): draft_email('Test\nBcc: x',[])
if __name__=='__main__': unittest.main()
