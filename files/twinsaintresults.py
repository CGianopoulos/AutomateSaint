import os
import re
import glob
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import ticker


#BG 0 is recurrence and 1 is best plane
BG = [0,1]
STRONG = [8.0, 13.0, 18.0, 23.0]
IOVS = [6.0, 11.0, 16.0, 21.0]
TWVOL = [0.07, 0.12, 0.18]

workdir = os.path.dirname(os.path.realpath(__file__)) 
biglist = []

#write total and individual result files, create a list of all information to use for plotting
with open('autosaintresult.txt','w') as outf:
    outf.write('Note: Results given here for overall result \n')
    outf.write('For each component see result.txt in respective directory \n\n')
    for i in range(len(STRONG)):
        for j in range(len(BG)):
            for k in range(len(TWVOL)):
                mylist = []
                if j == 0: 
                    BGS='RBG_'
                else: BGS='BPBG_'
                
                resultdir = workdir +"\\"+ BGS + str(int(STRONG[i])) + '_' + str(int(IOVS[i])) +'_tv'+ str(int(100*TWVOL[k]))+ "\\"
                
                mergedls = glob.glob( resultdir + '*_0m._ls')
                count = 0
                outlinestart = -50
                if mergedls == []:
                    outf.write('no *_0m._ls file in '+ resultdir +'\n')
                elif os.path.isfile(mergedls[0]) == True:

                    with open(mergedls[0],'r') as f:
                        contents = f.read()
                        for line in contents.split('\n'):
                            m = re.search('  Angstrms   #Obs', line)
                            if m:
                                outlinestart = count
                            if count == outlinestart:
                                #outf.write(mergedls[0]+'\n')
                                #outf.write(line+'\n')
                                mylist.append( BGS + str(int(STRONG[i])) + '_' + str(int(IOVS[i]))+'_tv'+ str(int(100*TWVOL[k])) )
                                mylist.append(line)
                            elif count > outlinestart and count <= outlinestart+11:
                                #outf.write(line+'\n')
                                mylist.append(line)
                            count += 1
                        if outlinestart ==-50: 
                            outf.write(resultdir+'\n no contents in *_0m._ls\n')

                        f.close()
                        outf.write(mergedls[0]+'\n')
                        for h in range(13):
                            
                            outf.write( mylist[len(mylist) - (13 - h)] )
                            outf.write('\n')
                        outf.write('\n')
                result = os.path.join(os.path.realpath(resultdir), 'result.txt')
                
                
                biglist.append(mylist[-13:])
                #print(len(mylist))
                #print(mylist[-13:])
                with open(result,'w') as ff:
                    ff.write('Note: Results given for each component 1 to n and for overall result\n\n')
                    for k in mylist:
                        k=k.replace('to','  ').replace('  Angstrms','AngstrmsTo')
                        ff.write( k +'\n')
                    ff.close()
    outf.close()
# Set up for plotting the result
# first make lists for correct labels and xarray/yarrays

names = []
res_shells = []
rsyms = []
for i in range(len(biglist)):
    names.append( str(str(biglist[i]).strip().split()[0]).strip("[").strip(",").strip("'") )
    res_shell = []
    rsym = []
    count = 0
    for line in biglist[i][:-1]:
        if 1 < count < 12:
            res_shell.append(line.strip().split()[1])
            rsym.append(line.strip().split()[6])
        count += 1
    res_shells.append(res_shell)
    rsyms.append(rsym)
#plot traces in two batches to separate line trace based on RBG or BPBG
fig, ax = plt.subplots() 
for i in range(len(names)):
    if names[i][0] == 'R' and names[i][-2:] == '18': 
        ax.plot(np.asarray(res_shells[i]), np.asarray(rsyms[i]), label = names[i], linestyle="-.", marker='o') 
    if names[i][0] == 'R' and names[i][-2:] == '12': 
        ax.plot(np.asarray(res_shells[i]), np.asarray(rsyms[i]), label = names[i], linestyle="--", marker='^')
    if names[i][0] == 'R' and names[i][-1:] == '7': 
        ax.plot(np.asarray(res_shells[i]), np.asarray(rsyms[i]), label = names[i], linestyle=":", marker='x')
for i in range(len(names)):
    if names[i][0] != 'R' and names[i][-2:] == '18': 
        ax.plot(np.asarray(res_shells[i]), np.asarray(rsyms[i]), label = names[i],dashes=[30, 5, 10, 5], marker='s')
    if names[i][0] != 'R' and names[i][-2:] == '12': 
        ax.plot(np.asarray(res_shells[i]), np.asarray(rsyms[i]), label = names[i],dashes=[60, 5, 10, 5], marker='p') 
    if names[i][0] != 'R' and names[i][-1:] == '7': 
        ax.plot(np.asarray(res_shells[i]), np.asarray(rsyms[i]), label = names[i],dashes=[60, 5, 10, 5], marker='*')        
#add plot formatting and save
#ax.legend(loc='out', ncol=2, fontsize='x-small')
plt.xlabel('up to Angstroms')
plt.ylabel('Rsym')
ax.invert_xaxis()
ax.tick_params(axis="y", direction='out', which='both')
ax.yaxis.set_major_locator(ticker.MultipleLocator(0.1))
ax.yaxis.set_minor_locator(ticker.MultipleLocator(0.025))
plt.grid(visible=True, which='both', axis='y')
box = ax.get_position()
ax.set_position([box.x0, box.y0, box.width * 0.8, box.height])

# Put a legend to the right of the current axis
ax.legend(loc='center left', bbox_to_anchor=(1, 0.5),  fontsize='x-small')
plt.savefig('autosaintgraph.png')
