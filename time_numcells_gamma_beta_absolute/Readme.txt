
then, from this dir:

python param_sweep_b0_g0.py ../project_10K
python param_sweep_b0_lower.py ../project_10K
python param_sweep_b0.py ../project_10K
python param_sweep_g0.py ../project_10K

# these will plot the gamma-T and beta-T plots and generate .csv files
python plot_gamma_time.py
python plot_beta_time.py

# these will find (via interpolation) gamma and beta values for the desired T values (to reach 10K cells)
python plot_gamma_time_csv.py 
python plot_beta_time_csv.py 

--> originally:
 15 ===> gamma: 0.0026
 27 ===> gamma: 0.3170
 68 ===> gamma: 0.7266
543 ===> gamma: 0.9505   (but this T value, 543, is probably too large for the beta value)


python param_sweep_b0_final4.py ../project_10K
python param_sweep_g0_final4.py ../project_10K

---------------

output_dir='output_b0.95_g0.95', frame=None, axes_fixed=False, colorbar_name=None, show_colorbar=False, scalar_name=None, xmin=None, xmax=None, ymin=None, ymax=None

python ../beta/plot_cell_scalars_4states.py -s beta_or_gamma -o final_cells_b0.0_g0.0026 -f -1 -a -x0 -800 -x1 800 -y0 -800 -y1 800

montage -geometry +0+0 -tile 4x1 output_b0.95_g0.0/keep.png output_b0.95_g0.5/keep.png output_b0.95_g0.8/keep.png output_b0.95_g0.95/keep.png physicell_beta0_gamma.png
