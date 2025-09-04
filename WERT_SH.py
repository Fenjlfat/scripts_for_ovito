
nameVeps = 'V1D4'
namePore= 'CUBE'
f = open('//mnt/disk1/SPH/SPH_DATA_ANN/CU/'+nameVeps+'/POROSITY/SPH_'+nameVeps+'_VOID.sh', 'w')
for RADIUS in 'R06', 'R08', 'R10', 'R11':
   for TEMPERATURE in 'T300', 'T600', 'T900':
      for DIRECT in 'V', 'X','B':
         nameFile1 = './ovitos /mnt/disk1/SPH/SPH_DATA_ANN/CU/'+nameVeps+'/POROSITY/SPH_MM_L3_CU_'+namePore+'_'+nameVeps+'_'+RADIUS+'_'+TEMPERATURE+'_'+DIRECT+'.py'
         
         f.write("cd //mnt/disk2/ovito-2.9.0-x86_64/bin/\n")
         f.write(nameFile1)
         f.write("\n\n")

namePore= 'SPHERE'
for RADIUS in 'R06', 'R08', 'R10', 'R11':
   for TEMPERATURE in 'T300', 'T600', 'T900':
      for DIRECT in 'V', 'X','B':
         nameFile1 = './ovitos /mnt/disk1/SPH/SPH_DATA_ANN/CU/'+nameVeps+'/POROSITY/SPH_MM_L3_CU_'+namePore+'_'+nameVeps+'_'+RADIUS+'_'+TEMPERATURE+'_'+DIRECT+'.py'
         
         f.write("cd //mnt/disk2/ovito-2.9.0-x86_64/bin/\n")
         f.write(nameFile1)
         f.write("\n\n")

f.close()


