"""First order sensitivity study; no measured efficiency or propulsion validation."""
import math,csv,sys

def estimate(mass_g,diameter_cm,eff,energy_wh=32.56,aux_w=12):
    mass=mass_g/1000; area=4*math.pi*(.127/2)**2; rho=1.225
    lift_g=(4/3)*math.pi*(diameter_cm/200)**3*1050
    thrust=max(0,(mass-lift_g/1000)*9.81)
    ideal=thrust**1.5/math.sqrt(2*rho*area)
    watts=ideal/eff+aux_w
    return [mass_g,diameter_cm,eff,round(lift_g,2),round(watts,2),round(.8*energy_wh/watts*60,2)]
if __name__=='__main__':
    w=csv.writer(sys.stdout); w.writerow(['mass_g_including_envelope','helium_diameter_cm','assumed_efficiency','net_gas_lift_g','hover_w','idealized_endurance_min'])
    for m in (958,1100,1300):
        for d in (0,30,60,90):
            for e in (.35,.48,.60): w.writerow(estimate(m,d,e))
