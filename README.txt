PARTIAL COMSOL MODEL-CONSTRUCTION AND DATA-PROCESSING MATERIALS

Contents
- CorePipeWallGeometry.java: a partial annular pipe-wall geometry-construction helper.
- geometry_parameters.csv: eight heat-pipe dimensions specified in the manuscript.
- calculation_workflow.txt: the existing pipe/core calculation sequence and output-processing procedure.
- case_definitions.csv: the four prescribed material/conductivity cases and their physical regions.
- data/axial_temperature_samples.csv: 48 actual saved samples, 12 per case, at an input power of 8.318 kW.
- data/pipe_wall_extrema.csv: four existing pipe-wall extrema records.
- data/core_summary.csv: four existing core temperature, displacement and regional-stress summaries.
- data/solid_stress_integrals.csv: stress integrals, reference volumes and stress values for four solid groups in each case.
- scripts/postprocess_examples.py: runnable standard-library Python example for computing differences, ratios and stress integral/volume checks.
- SHA256SUMS.txt: file integrity hashes.

Run the numerical example
python scripts/postprocess_examples.py
Or choose an output directory:
python scripts/postprocess_examples.py --output example_outputs
Python 3 is required; no additional Python packages or COMSOL licence are required for this post-processing example. Result tables are written to the chosen output directory.

Geometry helper prerequisites
The Java helper requires the COMSOL Java API and an existing component core, geometry geom, work plane wp, position features hp1 through hp60, and parameter rhp. It adds outer/inner circles and their difference. Pipe-center positions and the rest of the core construction are not supplied. The helper has not been compiled or executed for this delivery.

Data definitions
The maximum temperatures are maxima, not substituted volume means. Displacement summaries are maxima of displacement-vector magnitude. Stress equals the integral of local von Mises stress over each named undeformed solid region divided by its reference volume; it is not a local peak. The supplied reference volumes belong to the actually calculated core sector and are not multiplied under symmetry expansion. Units are included in CSV headers. See calculation_workflow.txt for physical-region and case distinctions.

Scope
This is a limited collection of geometry code, selected saved numerical outputs and a working post-processing example. It contains no .mph, full material functions, boundary-condition implementation, mesh, solver configuration or complete spatial fields. It does not independently reproduce the full COMSOL calculation. Source data and manuscript were not changed; no new physical solve was performed.
