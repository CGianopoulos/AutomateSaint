copy C:\frames\guest\autosaint\files\autosaint.py autosaint.py
python autosaint.py
copy *.sfrm %cd%\RBG_24_22\*.sfrm
copy *.sfrm %cd%\RBG_20_18\*.sfrm
copy *.sfrm %cd%\RBG_16_14\*.sfrm
copy *.sfrm %cd%\RBG_14_12\*.sfrm
copy *.sfrm %cd%\RBG_12_10\*.sfrm
copy *.sfrm %cd%\RBG_8_6\*.sfrm
copy *.sfrm %cd%\BPBG_24_22\*.sfrm
copy *.sfrm %cd%\BPBG_20_18\*.sfrm
copy *.sfrm %cd%\BPBG_16_14\*.sfrm
copy *.sfrm %cd%\BPBG_14_12\*.sfrm
copy *.sfrm %cd%\BPBG_12_10\*.sfrm
copy *.sfrm %cd%\BPBG_8_6\*.sfrm
cd RBG_24_22
runsaint.vbs
cd ..\BPBG_24_22
runsaint.vbs
cd ..\RBG_24_22
runsaint.vbs
cd ..\BPBG_20_18
runsaint.vbs
cd ..\RBG_20_18
runsaint.vbs
cd ..\BPBG_16_14
runsaint.vbs
cd ..\RBG_16_14
runsaint.vbs
cd ..\BPBG_14_12
runsaint.vbs
cd ..\RBG_14_12
runsaint.vbs
cd ..\BPBG_12_10
runsaint.vbs
cd ..\RBG_12_10
runsaint.vbs
cd ..\BPBG_8_6
runsaint.vbs
cd ..\RBG_8_6
runsaint.vbs
cd ..
python saintresults.py
del autosaint.py
del saintresults.py
cd RBG_24_22
del runsaint.vbs
cd ..\BPBG_24_22
del runsaint.vbs
cd ..\RBG_24_22
del runsaint.vbs
cd ..\BPBG_20_18
del runsaint.vbs
cd ..\RBG_20_18
del runsaint.vbs
cd ..\BPBG_16_14
del runsaint.vbs
cd ..\RBG_16_14
del runsaint.vbs
cd ..\BPBG_14_12
del runsaint.vbs
cd ..\RBG_14_12
del runsaint.vbs
cd ..\BPBG_12_10
del runsaint.vbs
cd ..\RBG_12_10
del runsaint.vbs
cd ..\BPBG_8_6
del runsaint.vbs
cd ..\RBG_6_8
del runsaint.vbs
cd ..
