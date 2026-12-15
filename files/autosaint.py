from tkFileDialog import askopenfilename
import os
import shutil

def vbswrite(elapsed_time):
    if elapsed_time <= 0: 
        timerequired = 25.0
    elif elapsed_time <= 60: 
        elapsed_time = 60
        timerequired = 2
    elif elapsed_time/60.00 >= 25.00 :
        timerequired = 25.0
    else:
        timerequired = 1.7*round(elapsed_time/60.00,2)
    with open('C:\\frames\\guest\\autosaint\\files\\runsaint.vbs','w') as vbscript:
        vbscript.write('Set objShell = CreateObject("WScript.Shell")\n')
        vbscript.write('objShell.run("saint")\n')
        vbscript.write('WScript.Sleep 100\n')
        vbscript.write('objShell.SendKeys "i{ENTER}"\n')
        vbscript.write('WScript.Sleep 100\n')
        vbscript.write('objShell.SendKeys "!{ENTER}"\n')
        vbscript.write('WScript.Sleep '+str(round(timerequired,2))+'*60*1000\n')
        #print('input minutes ',elapsed_time/60.00)
        #print('WScript.Sleep '+str(round(timerequired,2))+'*60*1000\n')
        #print('tr/elapsed', timerequired/ (elapsed_time/60.00) )
        vbscript.write('objShell.SendKeys "{ENTER}"\n')
        vbscript.write('WScript.Sleep 1000\n')
        vbscript.write('objShell.SendKeys "^{c}"\n')
        vbscript.close()
        
def twincheck(p4pin):
    istwin = 0
    with open(p4pin,'r') as p4p:
        for line in p4p:
            if line.strip().split()[0] == 'CELL2': 
                #print('twin')
                istwin = 1
        p4p.close()
    return istwin
        
#print(os.path.dirname(os.getcwd()) )
#print(os.path.dirname(os.path.realpath(__file__)))
inputp4p = askopenfilename(title="Select a P4P ",
                              filetypes=[("P4P file", "*.p4p")],
                              initialdir= os.path.dirname(os.path.realpath(__file__)) )
inputini = askopenfilename(title="Select a INI ",
                              filetypes=[("INI file", "*.ini")],
                              initialdir= os.path.dirname(os.path.realpath(__file__)) )

elapsed_time = os.path.getctime(inputp4p)- os.path.getmtime(inputini)
vbswrite(elapsed_time)
twinflag = twincheck(inputp4p)

#BG 0 is recurrence and 1 is best plane
BG = [0,1]
if  twinflag == 0:
    STRONG = [8.0, 12.0, 14.0, 16.0, 20.0, 24.0]   
    IOVS = [6.0, 10.0, 12.0, 14.0, 18.0, 22.0]
    TWVOL = [0.04]
elif twinflag == 1:
    STRONG = [8.0, 13.0, 18.0, 23.0]
    IOVS = [6.0, 11.0, 16.0, 21.0]
    TWVOL = [0.07, 0.12, 0.18]

for i in range(len(STRONG)):
    for j in range(len(BG)):
        for k in range(len(TWVOL)):
            with open(inputini,'r') as f:
                if j == 0: 
                    BGS='RBG_'
                else: BGS='BPBG_'

# set-up directories if needed and set up path 
                newinipath = os.path.dirname(os.path.realpath(__file__)) +"\\"+ BGS + str(int(STRONG[i])) + '_' + str(int(IOVS[i])) + "\\"
                if twinflag == 1:
                    newinipath = os.path.dirname(os.path.realpath(__file__)) +"\\"+ BGS + str(int(STRONG[i])) + '_' + str(int(IOVS[i])) +'_tv'+ str(int(100*TWVOL[k]))+"\\"
            
                if os.path.isdir(newinipath) == False: os.mkdir(newinipath)
                newini = newinipath + BGS + str(int(STRONG[i])) + '_' + str(int(IOVS[i])) + '.ini'
                if twinflag ==1:
                    newini = newini.replace('.ini','_tv'+str(int(100*TWVOL[k]))+'.ini')
            
                with open(newini,'w') as outf:
                    for line in f:
                    #print(line[0:11])                     
                        if line[0:8] == 'PLANEBG=':
                            line = 'PLANEBG='+str(BG[j])+'\n'
                        #print(line)
                        elif line[0:13] == 'STRONGTHRESH=':
                            line = 'STRONGTHRESH='+str(STRONG[i])+'\n'
                        #print('line')
                        elif line[0:11] == 'LS_IOVS_MAX':
                            line = 'LS_IOVS_MAX='+str(IOVS[i])+'\n'
                        #print(line)
                        elif line[0:8] == 'OUTNAME=' :
#                        print( line)
                            newout = '\\work\\'+BGS+str(int(STRONG[i]))+"_"+str(int(IOVS[i]))+'\\'
                            if twinflag==1:
                                newout = '\\work\\'+BGS+str(int(STRONG[i]))+"_"+str(int(IOVS[i]))+'_tv'+str(int(100*TWVOL[k]))+'\\'
                            line = line.replace('\\work\\',newout)
#                        print(newout)
#                        print(line)
                        #newout2 = newinipath+BGS+str(int(STRONG[i]))+"_"+str(int(IOVS[i]))+'\\'
                        #line = 'OUTNAME'+newout2
                        elif line[0:6] == 'AMNAME' :
                            line= 'AMNAME=$OLD\n'
                        elif line[0:8] == 'PARNAME=' :
                            line = 'PARNAME='+inputp4p+'\n'
                            line = line.replace('/',"\\")
                        elif line[0:12] == 'IFIXSPOTSIZE' and twinflag ==1:
                            line = 'IFIXSPOTSIZE=1\n'
                        elif line[0:13] == 'TWINMINCOMVOL' and twinflag ==1:
                            line = 'TWINMINCOMVOL='+str(TWVOL[k])+'\n'
                        elif line[0:12] == 'TWINBOXRATIO' and twinflag ==1:
                            line = 'TWINBOXRATIO=1.8\n'
                        outf.write(line)
                    outf.close()
                    shutil.copy(newini, newinipath+'saint.ini')
                
#                print(os.path.isfile('C:\\frames\\guest\\autosaint\\runsaint.vbs'))
                    shutil.copy('C:\\frames\\guest\\autosaint\\files\\runsaint.vbs',newinipath+'runsaint.vbs')
                    
                    if twinflag == 0:
                        shutil.copy('C:\\frames\\guest\\autosaint\\files\\saintresults.py',os.path.dirname(os.path.realpath(__file__))+"\\"+'saintresults.py')
                    elif twinflag == 1:
                        shutil.copy('C:\\frames\\guest\\autosaint\\files\\twinsaintresults.py',os.path.dirname(os.path.realpath(__file__))+"\\"+'twinsaintresults.py')
                f.close()
    