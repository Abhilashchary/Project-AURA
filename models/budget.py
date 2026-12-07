"""First-order reproducible estimates; not flight performance measurements."""
import csv, math, pathlib, json
ROOT=pathlib.Path(__file__).resolve().parents[1]
def calculate(mass_g=900, prop_mm=127, pack_wh=32.56, efficiency=.48, aux_w=12, rho=1.2):
    if not (mass_g>0 and prop_mm>0 and pack_wh>0 and 0<efficiency<=1 and aux_w>=0 and rho>0):
        raise ValueError('Invalid engineering inputs')
    area=4*math.pi*(prop_mm/2000)**2
    thrust=mass_g/1000*9.80665
    ideal=thrust**1.5/math.sqrt(2*rho*area)
    power=ideal/efficiency+aux_w
    return dict(mass_g=mass_g, disk_area_m2=area, induced_ideal_w=ideal, estimated_total_w=power, hover_min=pack_wh*.8/power*60, required_static_gf_per_motor=mass_g/2, nominal_current_a=power/14.8, helium_diameter_m=(6*(mass_g/1000)/1.05/math.pi)**(1/3), rotor_center_gap_mm=300/math.sqrt(2)-prop_mm, envelope_mm=300/math.sqrt(2)+150)
if __name__=='__main__':
    rows=list(csv.DictReader((ROOT/'hardware/bom.csv').open()))
    mass=sum(float(r['Total_mass_g_est']) for r in rows)
    print(json.dumps({'baseline':calculate(mass),'efficiency_sensitivity':{str(e):calculate(mass,efficiency=e)['hover_min'] for e in [.35,.48,.60]},'mass_sensitivity':{str(m):calculate(m)['hover_min'] for m in [750,900,1050]}},indent=2))
