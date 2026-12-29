# Agent-based model of a growing monolayer using PhysiCell

This repository provides a PhysiCell model and simulation results for a growing (2D) monolayer. This is one "reference model" in the [OpenVT](https://www.openvt.org/) project. 

General documentation for PhysiCell - installation and more is at [physicell.org](https://physicell.org/). Note that Python is not needed for the core PhysiCell. However, Python (plus additional modules) is needed to run the analysis scripts. Python is also needed if you choose to use [PhysiCell Studio](https://physicell-studio.readthedocs.io/en/latest/introduction.html#desktop-tool).

This monolayer project has distinct, but related, sub-projects:
<ul>
  <li>11 overlapping, horizontally aligned cells, undergoing mechanical relaxation</li>
  <li>21 cells: 11+10 undergoing relaxation</li>
  <li>a growing monolayer of 1000 cells (100 runs), with no contact inhibition on growth</li>
  <li>a growing monolayer of 10000 cells, with contact inhibition on growth, based on two computed values</li>
  <ul>
    <li>gamma: percentage of a cell's free boundary</li>
    <li>beta: percentage of a cell's free area</li>
  </ul>
</ul>

<!-- ========================================================================= -->
---
## Simple mechanical relaxation

### 11 and 21 cells, simple relaxation

In a simple model leading up to the monolayer model, we have 11 cells along the x-axis. 
Each cell overlaps its neighbor by a radius length (R=5) at t=0 and then the model undergoes 
its normal relaxation (repulsion only, there's no cell-cell adhesion).

The time to reach 90% relaxed width will represent a cell cycle duration (when cell division would occur). However, based on early results, we eventually chose to use 5x this duration time to be 1 T (a calibrated unit of time).

```
$ make load PROJ=cells11_final
$ make 
$ project
```

The `project` executable (you may need `.exe` suffix on Windows) will, by default, load the model configuration 
file `config/PhysiCell_settings.xml` and run the simulation. The 11 horizontally-aligned, compressed cells will 
simply repel from one another and come to equilibrium. 
When the cells have reached 90% of their "relaxed" (each cell just touching its neighbor(s)) state, the time (in PhysiCell "min" units) will will become 1 T in our agreed-upon calibrated time units. This (PhysiCell) time (for the 1 T calibrated time) is written to an output file:
```
$ more output_11cells/time_90pct.txt
88.7
```
When the simulation reaches a calibrated T > 10, it exits. This "time to reach 90% relaxation" is used to determine the duration for a cell cycle in the full, growing monolayer model. After some experimenting, it was determined to use 5x 1 T units for a cell cycle. So for PhysiCell, we use `5 * 88.7 = 443.5` PhysiCell mins. This is used in later configuration files.

```
$ python analysis/plot_11cells_crop.py 887
(generates pc_plot_11cells.csv)
```
<img src="images/physicell_relax11.png" width=400/>

<hr>
Next, we added 5 additional cells to each end of the 11 cells, for a total of 21 cells, and compared the relaxation mechanics, of both the inner 11 cells and the outer 21, with other modeling frameworks.

```
$ make load PROJ=cells21_final
$ make 
$ project  

$ python analysis/plot_21cells_crop.py 1440
(generates pc_plot_21cells_width.csv)
```
<img src="images/physicell_relax21.png" width=400/>

<img src="images/mechanics_cells21_relax_2026-04-22.gif" width=400/>

<hr>
<!-- ========================================================================= -->

## Replicates for 1000 cells with no contact inhibition

```
$ make load PROJ=cells_1000_final
$ make 
$ project  
```
Once again, this uses `config/PhysiCell_settings.xml` by default. In that file, we set the gamma and beta thresholds=0 (seen here using the Unix `grep`):
```
$ grep gamma config/PhysiCell_settings.xml 
        <gamma_threshold type="double" units="" description="">0</gamma_threshold>
$ grep beta config/PhysiCell_settings.xml
        <beta_threshold type="double" units="" description="">0</beta_threshold>
```

Terminology:
* gamma - fraction of a cell's surface that is free (not overlapping with neighbor cells)
* beta - fraction of a cell's area that is free (not overlapping with neighbor cells)

For this part of the project, we run 100 replicates of a growing monolayer, with no contact inhibition, up to 1000 cells. 
```
<path-to-root>/cdf_100x1000$ python ../beta/param_00_1000cells_cell_area.py ../project
...
Your output results will appear in these directories:
    ['bg00_cells1000_0',  ... ,'bg00_cells1000_99']
```

Next, we run a sequence of commands, bundled in a shell script, to generate .csv files containing relevant data (`x_pos,y_pos,radius_i,f_i,a_i`) and zip them together to upload for comparative analysis with other frameworks.
```
<path-to-root>/cdf_100x1000$ sh create_csv_zip.sh
```

Optionally, run a plotting script (from Dr. Domenic Germano (@DGermano8)), to see both PDF and CDF plots, and snapshots of the monolayer cells:
```
<path-to-root>/cdf_100x1000$ python ../analysis/cdf.py 100
```

<img src="images/pdf_cdf_gamma_beta_v2.png" width="600" />
<img src="images/cells1000_radii_gamma_beta_v2.png" width="600" />

We then generate a probability density function and cumulative density function for both gamma and beta. From the root directory, run:

```
$ python beta/all_CDF_percentiles.py 100 cdf_100x1000  bg00_cells1000_ f_i
$ python beta/all_CDF_percentiles.py 100 cdf_100x1000  bg00_cells1000_ a_i
```
<!-- ========================================================================= -->
---
## Time to reach for 10000 cells for varying beta, gamma
<img src="images/beta_time_10K_final.png" width="400" /><img src="images/gamma_time_10K_final.png" width="400" />

[gamma_time_10K.csv](results/gamma_time_10K.csv), [beta_time_10K.csv](results/beta_time_10K.csv)

<hr>
<!-- ========================================================================= -->

## 10000 cells with contact inhibition

```
$ make load PROJ=cells_10K
$ make 
$ project  
```

<img src="images/zoom_10K_f_i_max_inhibition.png" width="500" />

Zoomed ROI of the 10K cells monolayer, coloring by `f_i` (fraction of free cell surface), using gamma and beta thresholds = 1.0 (max for each). Note that daughter cells have stochastic growth since each acquires a doubling area size of `A = A_0 *  N(2, 0.4)` (normal random distribution).

### 5x5 phase diagram for f_i, a_i values

Once we have the CDF for both gamma and beta, we choose fixed percentiles to map back to actual values that will be used as thresholds in the 10K cell monolayer simulations.

<img src="images/f_i_values_from_CDF.png" width="400" />  <img src="images/a_i_values_from_CDF.png" width="400" />

These percentiles map into the following gamma and beta thresholds that will be used to compute the 5x5 phase diagram:
<!-- 5/19/26 - after removing the rest_length_factor -->
```
gamma_vals=  [0.0, 0.639, 0.780, 0.880, 0.893]
beta_vals=  [0.0, 0.962, 0.980, 0.990, 0.993]
```

## PhysiCell version

The base version of PhysiCell used for this model was 1.14.2, but it also included some modifications from pull requests. 

## Funding

National Science Foundation 2303695, National Cancer Institute 1U24CA284156-01A1, and the Jayne Koskinas Ted Giovanis Foundation for Health and Policy.
