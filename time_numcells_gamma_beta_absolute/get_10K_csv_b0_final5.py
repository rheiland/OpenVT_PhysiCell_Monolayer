#  Get CSV info for final (10K) cells of gamma sweep (beta=0):
#   x,y,r,inhibited
# 
import os
# import sys
import numpy as np
import csv
import glob
from pyMCDS_cells import pyMCDS_cells

cell_cycle_duration = 443.5    # 5*T

gamma_final5 = [0.0026, 0.317, 0.7266, 0.887, 0.933]
print("gamma_final5=",gamma_final5)

for beta in [0.0]:
    # for gamma in gamma_final5:
    # for gamma, tval in zip(gamma_final5, calib_time):
    # for gamma, tval in zip(gamma_final5, calib_time):
    for gamma in gamma_final5:
        # save_interval = tval * cycle_duration / num_samples
        data_dir = "final_cells_b" + str(beta) + "_g" + str(gamma)

        # xml_file_out = os.path.join(data_dir, 'config.xml')  # copy config file into the output dir

        os.chdir(data_dir)
        xml_files = glob.glob('output*.xml')
        os.chdir('..')
        xml_files.sort()
        # print('xml_files = ',xml_files)

        ds_count = len(xml_files)
        # print("ds_count = ",ds_count)
        # ds_count = 192
        # print("----- ds_count = ",ds_count)
        mcds = [pyMCDS_cells(xml_files[i], data_dir) for i in range(ds_count)]

        tval = np.linspace(0, mcds[-1].get_time(), ds_count)

        # extract: x,y,r,a,f  (Dom will compute inhibition boolean based on these and render)
        df_cells = mcds[-1].get_cell_df()
        xvals = df_cells['position_x']
        yvals = df_cells['position_y']
        radii = df_cells['cell_radius']
        a_i = df_cells['a_i']
        f_i = df_cells['f_i']
        inhibition_value = df_cells['beta_or_gamma']

        tval /= cell_cycle_duration
        # print("tval= ",tval)
        final_time = tval[-1]
        print(f'{data_dir} --- final calib time= {final_time}')

        file_out = f'physicell_10K_b0_g{gamma}.csv'
        print("--> ",file_out)
        with open(file_out, "w", newline="") as file:
            writer = csv.writer(file)
            # writer.writerow(['x','y','inhibition'])
            writer.writerow(['x','y','r','a','f','inhibition_value'])
            for jdx in range(len(xvals)):
                writer.writerow([xvals[jdx],yvals[jdx],radii[jdx],a_i[jdx],f_i[jdx],inhibition_value[jdx]])