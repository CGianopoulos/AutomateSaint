to run:
>copy and paste autosaint.bat into your /work/ directory from c:\frames\guest\autosaint\autosaint.bat
double-click it to run.

> it will ask you to enter y for a twin or n which will then do a twin or not twin integration - any other input it won't run at all

>you will be prompted to select a p4p and ini
MAKE SURE that they are corresponding (i.e. if you sort by date they will have same
date/time but separated but a minute or few minutes)

>do not use computer while it is running (it needs to keep windows focused to send commands)
it will take at minimum 24 minutes but could take longer.

>you will get a result file in the /work/ directory
autosaintresult.txt 

>if there are errors it will print into the autosaintresult.txt

REQUIREMENTS:
>directory called
C:\frames\guest\autosaint
>that contains the following scripts
autosaint.py
saintresults.py
twinsaintresults.py
runsaint.vbs
runautosaint.bat
runtwinsaint.bat

the autosaintgraph.png has a plot of the results. 

NOTES:
>For a good data set, you shouldn't find much difference in the results.
>If something goes wrong, you might need to open the task manager
go to details
terminate wscript.exe