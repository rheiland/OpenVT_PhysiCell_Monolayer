# This script provides simple parameter exploration functionality. The script creates
# a new folder (subdirectory) for each set of parameters, makes changes to a default 
# configuration (.xml) file using specified parameter values (in an accompanying .txt file),
# copies the new config file into the new folder, then
# runs the simulation (in the background) which writes results into the new folder.
# 

import xml.etree.ElementTree as ET
from shutil import copyfile
import os
import sys
# import subprocess
import numpy as np

# print(len(sys.argv))
if (len(sys.argv) < 2):
  usage_str = "Usage: %s <exec_pgm>" % (sys.argv[0])
  print(usage_str)
  print("e.g.:  python param_sweep.py project")
  exit(1)
else:
   exec_pgm = sys.argv[1]

background_str = " &"  # works on Unix
background_str = " "  # works on Unix
if sys.platform == 'win32':
    background_str = ""

xml_file_in = 'config_numcells_gamma_beta.xml'
xml_file_out = 'temp.xml'
copyfile(xml_file_in, xml_file_out)

tree = ET.parse(xml_file_out)
xml_root = tree.getroot()
# first_time = True
output_dirs = []

gamma_vals= [0.0, 0.0029450028644981818, 0.008228990470460556, 0.013619917029870776, 0.019314567503481206, 0.02478582490394266, 0.03036284865326666, 0.0364014405206692, 0.04239636958971775, 0.048120167384105315, 0.054316783154569316, 0.06067677848343253, 0.06696853374344902, 0.07322483338276495, 0.08005842943218641, 0.08702657760650996, 0.09426260233213173, 0.10146700643334086, 0.1088790721571855, 0.116665911194842, 0.1238550925417644, 0.13179593401451734, 0.1401325613257128, 0.1486312652743936, 0.15733207545085548, 0.16659556028184472, 0.1761968197637606, 0.18565173689748918, 0.1957302649788397, 0.2059211212286587, 0.21643600525045084, 0.22753195695528622, 0.23885519270259029, 0.25085947610588755, 0.2640144150383674, 0.27830695157624197, 0.2919955037341549, 0.3070705095761496, 0.32259632723281684, 0.3399704991407009, 0.3587750382869969, 0.3798459732853822, 0.40352068257864554, 0.42832229830801244, 0.4574046892858961, 0.49077756096445124, 0.5261274863221703, 0.5661199406972487, 0.6027349198037016, 0.6385689711073729, 0.6716598614317544, 0.7158756980002475, 0.7490687979598111, 0.7803865174581066, 1.0] 

beta_vals= [0.0, 0.31987457710772477, 0.5202288352826978, 0.5466118947206967, 0.56399266146327, 0.5777720483542305, 0.5890208480822398, 0.5983142104168373, 0.6065797636160583, 0.6135591992302368, 0.619439860595933, 0.6251725679436497, 0.6300413216781622, 0.6347515869233645, 0.6395434130041172, 0.6438889206834478, 0.647945815318765, 0.6520969438999233, 0.656086069221789, 0.6598961644951786, 0.6636107738694795, 0.6673799263707259, 0.6710784856222243, 0.6747340864962765, 0.6781295605641826, 0.6818957270649578, 0.6853868240483141, 0.688784161514344, 0.6920448830933085, 0.6953016891321266, 0.6987158407019833, 0.7019867533838895, 0.7051324474816278, 0.7083412120622355, 0.7114976582674915, 0.7147112420878418, 0.7177814356502766, 0.7209781142203968, 0.7241879247772186, 0.72730089541106, 0.7304949195490611, 0.7335818806163062, 0.7366033351152942, 0.7397963464556064, 0.7429364297449894, 0.7460256207593575, 0.7491392726026644, 0.7524094415765042, 0.7556787326877202, 0.759123933420336, 0.7623445077175182, 0.7656154588865464, 0.7688533956264016, 0.7722444739920004, 0.7757778398408538, 0.778970310947463, 0.7824506683995615, 0.7857854087438242, 0.7892931330564622, 0.7928491893090476, 0.7963022848627661, 0.7997872531931136, 0.8034879589020318, 0.8070475916681397, 0.8108067250331414, 0.8145404083843898, 0.8182667958085795, 0.8220013329424563, 0.8258344260982703, 0.8298908723840203, 0.8335532320554173, 0.8374723953611684, 0.841533219273115, 0.8457742302671254, 0.8500676219577364, 0.8542441723057789, 0.8583085968902489, 0.8626195904632857, 0.8667715462054852, 0.870968938767581, 0.8754642707173385, 0.8799867661283717, 0.8845423075121565, 0.8895338890236385, 0.8942334567300667, 0.8989877285364752, 0.9036980813283395, 0.9085583571101054, 0.9135055049502396, 0.9188318815584046, 0.9245072210217026, 0.9307539080684173, 0.9367986381352549, 0.9431123414517925, 0.9496787072991246, 0.9561630720058738, 0.9620202184189846, 0.9670150784459878, 0.9713088719147825, 0.9755279858157329, 0.9804240754000603, 1.0]

# for beta in [0.0]:
for gamma in [0.0]:
    # for beta in np.arange(0.0, 1.005, 0.01):   # 100 samples
    for beta in beta_vals:
        folder_name = "out_num_cells_b" + str(beta) + "_g" + str(gamma)
        output_dirs.append(folder_name)
        if (not os.path.exists(folder_name)):
            print("--- mkdir ", folder_name)
            os.makedirs(folder_name)

        xml_file_out = os.path.join(folder_name, 'config.xml')  # copy config file into the output dir

        print('---write config file (and start sim): ', xml_file_out)
        # tree.write(xml_file_out)   # will create folder_name/config.xml
        log_file = folder_name + ".log"  
        cmd =  exec_pgm + " " + xml_file_out + " > " + log_file + " " + background_str
        # print("----- cmd = ",cmd)
        # os.system(cmd)   # <------ Execute the simulation
        # subprocess.Popen([exec_pgm, xml_file_out])
        # with open(log_file,"w") as outf:
        #     subprocess.Popen([exec_pgm, xml_file_out],stdout=outf)

        try:
            xml_root.find('.//' + 'folder').text = str(folder_name)   # beware of rules folder!
        except:
            print("--- Error setting output folder")
            exit(-1)

        try:
            xml_root.find('.//' + 'beta_threshold').text = str(beta)
            xml_root.find('.//' + 'gamma_threshold').text = str(gamma)
        except:
            print("--- Error setting beta or gamma")
            exit(-1)

        xml_file_out = os.path.join(folder_name, 'config.xml')  # copy config file into the output dir
        tree.write(xml_file_out)   # will create folder_name/config.xml

        print("----- cmd = ",cmd)
        os.system(cmd)   # <------ Execute the simulation

#---------------
if True:
    for beta in [0.0]:
        for gamma in gamma_vals:
            folder_name = "out_num_cells_b" + str(beta) + "_g" + str(gamma)
            output_dirs.append(folder_name)
            if (not os.path.exists(folder_name)):
                print("--- mkdir ", folder_name)
                os.makedirs(folder_name)

            xml_file_out = os.path.join(folder_name, 'config.xml')  # copy config file into the output dir

            print('---write config file (and start sim): ', xml_file_out)
            # tree.write(xml_file_out)   # will create folder_name/config.xml
            log_file = folder_name + ".log"  
            cmd =  exec_pgm + " " + xml_file_out + " > " + log_file + " " + background_str
            # print("----- cmd = ",cmd)
            # os.system(cmd)   # <------ Execute the simulation
            # subprocess.Popen([exec_pgm, xml_file_out])
            # with open(log_file,"w") as outf:
            #     subprocess.Popen([exec_pgm, xml_file_out],stdout=outf)

            try:
                xml_root.find('.//' + 'folder').text = str(folder_name)   # beware of rules folder!
            except:
                print("--- Error setting output folder")
                exit(-1)

            try:
                xml_root.find('.//' + 'beta_threshold').text = str(beta)
                xml_root.find('.//' + 'gamma_threshold').text = str(gamma)
            except:
                print("--- Error setting beta or gamma")
                exit(-1)

            xml_file_out = os.path.join(folder_name, 'config.xml')  # copy config file into the output dir
            tree.write(xml_file_out)   # will create folder_name/config.xml

            print("----- cmd = ",cmd)
            os.system(cmd)   # <------ Execute the simulation

print("\n ------\n Your output results will appear in these directories:\n   ",output_dirs)
print("and check for a .log file of each name for your terminal output from each simulation.\n")
