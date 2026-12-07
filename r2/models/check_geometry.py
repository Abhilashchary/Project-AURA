"""Reproduce mesh QA and R2 mass/endurance estimates. Requires trimesh and numpy."""
import csv, json, math, pathlib, sys
import trimesh
ROOT=pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'models'))
from budget import calculate
parts={}
for p in sorted((ROOT/'r2/cad').glob('*.stl')):
    m=trimesh.load_mesh(p)
    parts[p.stem]={'watertight':bool(m.is_watertight),'winding_consistent':bool(m.is_winding_consistent),'connected_bodies':len(m.split()),'volume_mm3':round(m.volume,2),'solid_PLA_g':round(m.volume*.00124,2),'bounds_mm':m.bounds.round(3).tolist()}
    assert m.is_watertight and m.is_winding_consistent and m.volume>0 and len(m.split())==1,p
assert len(parts)==4
# Ellipse perimeter vs nearest nominal guard. Sampling error negligible for this coarse layout check.
p=300/math.sqrt(8)
min_distance=min(math.hypot(p-75*math.cos(i*math.tau/36000),p-60*math.sin(i*math.tau/36000)) for i in range(36000))
clearance=min_distance-75
assert clearance>5
r1=list(csv.DictReader((ROOT/'hardware/bom.csv').open()))
base=sum(float(r['Total_mass_g_est']) for r in r1 if r['ID'] not in ('B15','B19'))
# R1 masses: FC 40 and H-Flow 18; select Model B 46.8, retain H-Flow case allowance 18.
# New shell parts and separate retention/support/LED-mount allowance; no landing gear yet.
parts_mass=sum(x['solid_PLA_g'] for x in parts.values())
retention=20; reserve=50
estimated=base+6.8+parts_mass+retention
result={'parts':parts,'shell_to_guard_plan_clearance_mm':round(clearance,2),'clearance_method':'36000-point elliptical perimeter sample, nominal rigid geometry only','mass_reconciliation_g':{'R1_except_old_accessories_and_reserve':base,'FC_revision_delta':6.8,'new_solid_parts':round(parts_mass,2),'retention_and_mount_allowance':retention,'unallocated_reserve':reserve,'estimated_without_reserve':round(estimated,2),'design_budget':round(estimated+reserve,2)},'endurance_without_reserve':calculate(estimated),'endurance_at_budget':calculate(estimated+reserve),'not_validated':['actual part mass','cabling and support geometry','landing gear','guard rating','airflow','thermal performance','flight']}
print(json.dumps(result,indent=2))
