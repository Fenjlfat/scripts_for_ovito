SCALE_SYSTEM = 'MM'
LENGHT = 'L3'

nameMetall = 'CU' 
#namePore= 'SPHERE'
namePore= 'CUBE'

nameVeps = 'V1D4'

path_to_file = '//mnt/disk1/SPH/SPH_DATA_ANN/CU/'
for RADIUS in 'R06', 'R08', 'R10', 'R11':
   for TEMPERATURE in 'T300', 'T600', 'T900':
      for DIRECT in 'V', 'X', 'B':
         nameFile = "SPH_"+SCALE_SYSTEM+"_"+LENGHT+"_"+nameMetall+"_"+namePore+"_"+nameVeps+"_"+RADIUS+"_"+TEMPERATURE+"_"+DIRECT+""
         
         path_to_dump = '"'+path_to_file+''+nameVeps+'/'+nameFile+'.dump"'
         
         nameFile2 = "f = open('"+path_to_file+""+nameVeps+"/POROSITY/"+nameFile+"_POROSITY.txt', 'w')"
         
         f = open(''+path_to_file+''+nameVeps+'/POROSITY/'+nameFile+'.py', 'w')
         f.write("import ovito\n")
         f.write("import math\n")
         f.write("from ovito.io import import_file\n")
         f.write("from ovito.io import export_file\n")
         f.write("from ovito.modifiers import *\n")
         f.write("from pprint import pprint\n")
         f.write("node = import_file("+path_to_dump+", multiple_frames = True)\n")

         f.write("mod = ConstructSurfaceModifier(radius = 0.2)\n")
         f.write("modDXA = DislocationAnalysisModifier()\n")
         f.write("node.modifiers.append(mod)\n")
         f.write("node.modifiers.append(modDXA)\n")
         f.write(nameFile2)
         neme = '\nf.write("%s %s %s %s %s %s %s %s %s %s %s\\n" % ("frame", "t(ps)", "R(nm)", "LenDisl(nm)", "RHOD(1/mkm2)", "Nfcc", "surf_area", "sol_vol", "tot_vol", "void_vol", "porosity"))\n' 
         f.write(neme)
         f.write("f_start = 0\n")


         f.write("for frame in range(f_start, ovito.dataset.anim.last_frame+1):\n")    
         f.write("   node.compute(frame)\n")
         f.write('   print("Frame number %d" % frame)\n')
         f.write("   surface_area = node.output.attributes['ConstructSurfaceMesh.surface_area']\n")
         f.write("   solid_volume = node.output.attributes['ConstructSurfaceMesh.solid_volume']\n")
         f.write("   total_volume = node.output.cell.volume\n")
         f.write("   void_volume = total_volume - solid_volume\n")
         f.write("   alpha = void_volume / total_volume\n")
         f.write("   porosity = void_volume / total_volume\n")
         f.write("   if void_volume>0:\n")
         f.write("      void_R = math.pow(3.0*void_volume/(4.0*math.pi),(1.0/3.0))/10\n")
         f.write("   else:\n")
         f.write("      void_R = 0.0\n")
         f.write("   total_line_length = node.output.attributes['DislocationAnalysis.total_line_length']/10.0\n")
         f.write("   number_sigments = len(node.output.dislocations.segments)\n")
         f.write("   counts_HCP = node.output.attributes['DislocationAnalysis.counts.HCP']\n")
         f.write("   time = frame * 1.0\n")
         f.write("   RHOD = total_line_length*10.0 / solid_volume * 1.0e+8\n")

         f.write("   pprint(node.output.cell.volume)\n")
         neme2 = '   f.write("%d %e %e %e %e %e %e %e %e %e %e\\n" % (frame, time, void_R, total_line_length, RHOD,  counts_HCP, surface_area, solid_volume, total_volume, void_volume, porosity))\n'
         f.write(neme2)


         f.write('print("Done")\n')
         f.write("f.close()\n")
f.close()

         
