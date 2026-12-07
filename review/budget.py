"""Build the review BOM and output hover sensitivity from the R2 mesh report."""
import csv
import json
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parent
sys.path.insert(0, str(root / 'models'))
from budget import calculate

with (root / 'hardware/bom.csv').open() as source:
    rows = list(csv.DictReader(source))
parts = [(r['ID'], r['Reference or specification'], int(r['Qty']),
          float(r['Unit_mass_g_est']), r['Status']) for r in rows
         if r['ID'] not in ('B07', 'B15', 'B19')]
parts.append(('B07', 'Pixhawk 6C Mini Model B', 1, 46.8, 'catalog allocation'))
meshes = json.loads((root / 'r2/validation/geometry_and_mass.json').read_text())
for name, record in meshes['parts'].items():
    parts.append((name, 'R2 solid PLA mesh', 1, record['solid_PLA_g'], 'calculated'))
for name, qty, mass in [('Retention and mounts', 1, 20), ('Horizontal range modules', 4, 5),
                        ('Upper range module', 1, 5), ('Sensor carrier and leads', 1, 15),
                        ('Landing feet', 4, 5), ('Landing marker camera and interface', 1, 15),
                        ('Mass contingency', 1, 50)]:
    parts.append((name, 'Design allocation', qty, mass, 'assumption'))
with (here / 'aircraft-bom.csv').open('w') as out:
    writer = csv.writer(out)
    writer.writerow(['item', 'description', 'quantity', 'unit_g', 'basis'])
    writer.writerows(parts)
mass = sum(q * m for _, _, q, m, _ in parts)
results = {str(e): calculate(mass, efficiency=e, aux_w=16) for e in (.35, .48, .60)}
(here / 'performance.json').write_text(json.dumps(results, indent=2) + '\n')
