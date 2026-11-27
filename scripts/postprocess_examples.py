"""Process the supplied saved outputs; no simulation or external software call."""
from pathlib import Path
import argparse,csv,math
ROOT=Path(__file__).resolve().parent.parent

def read(name):
    with (ROOT/'data'/name).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))

def write(path,rows,fields):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)

def main(output):
    output.mkdir(parents=True,exist_ok=True)
    integral_checks=[]
    for r in read('solid_stress_integrals.csv'):
        volume=float(r['reference_volume_m3'])
        if volume<=0:raise ValueError('Reference volume must be positive')
        stress=float(r['stress_volume_integral_MPa_m3'])/volume
        reported=float(r['equivalent_stress_MPa'])
        if not math.isclose(stress,reported,rel_tol=1e-12,abs_tol=1e-10):
            raise ValueError('Stress statistic does not match its numerator and denominator')
        integral_checks.append({'case_id':r['case_id'],'solid_region':r['solid_region'],'recomputed_equivalent_stress_MPa':stress,'absolute_difference_MPa':abs(stress-reported)})
    write(output/'stress_integral_check.csv',integral_checks,list(integral_checks[0]))
    changes=[]
    for filename,object_name,quantities in [
        ('pipe_wall_extrema.csv','pipe_wall',[('max_wall_temperature_K','K'),('max_total_wall_displacement_mm','mm')]),
        ('core_summary.csv','core',[('max_core_temperature_K','K'),('max_core_total_displacement_mm','mm'),('fuel_equivalent_stress_MPa','MPa'),('matrix_equivalent_stress_MPa','MPa'),('beryllium_oxide_equivalent_stress_MPa','MPa'),('pipe_wall_equivalent_stress_MPa','MPa')])]:
        records={r['case_id']:r for r in read(filename)}
        for material in ['Mo13Re','SiC']:
            a=records[material+'_unirradiated'];b=records[material+'_degraded']
            for quantity,unit in quantities:
                before=float(a[quantity]);after=float(b[quantity])
                changes.append({'object':object_name,'material':material,'quantity':quantity,'unit':unit,'unirradiated':before,'degraded':after,'difference':after-before,'degraded_over_unirradiated':after/before if before else '', 'change_percent':100*(after-before)/before if before else ''})
    write(output/'conductivity_state_changes.csv',changes,list(changes[0]))
    samples=read('axial_temperature_samples.csv')
    assert len(samples)==48 and len(set(r['case_id'] for r in samples))==4
    print('Processed 48 selected axial samples, 4 pipe summaries, 4 core summaries and 16 solid-region stress records.')
    print('Stress integral/volume checks passed. Differences and ratios were written to '+str(output))
    print('No COMSOL solver was launched. This is post-processing of saved outputs only.')
    return changes

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=ROOT/'outputs')
    main(parser.parse_args().output.resolve())
