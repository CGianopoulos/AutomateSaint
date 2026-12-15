copy C:\frames\guest\autosaint\files\autosaint.py autosaint.py
python autosaint.py


copy *.sfrm %cd%\RBG_23_21_tv7\*.sfrm
copy *.sfrm %cd%\RBG_18_16_tv7\*.sfrm
copy *.sfrm %cd%\RBG_13_11_tv7\*.sfrm
copy *.sfrm %cd%\RBG_8_6_tv7\*.sfrm

copy *.sfrm %cd%\BPBG_23_21_tv7\*.sfrm
copy *.sfrm %cd%\BPBG_18_16_tv7\*.sfrm
copy *.sfrm %cd%\BPBG_13_11_tv7\*.sfrm
copy *.sfrm %cd%\BPBG_8_6_tv7\*.sfrm

copy *.sfrm %cd%\RBG_23_21_tv12\*.sfrm
copy *.sfrm %cd%\RBG_18_16_tv12\*.sfrm
copy *.sfrm %cd%\RBG_13_11_tv12\*.sfrm
copy *.sfrm %cd%\RBG_8_6_tv12\*.sfrm

copy *.sfrm %cd%\BPBG_23_21_tv12\*.sfrm
copy *.sfrm %cd%\BPBG_18_16_tv12\*.sfrm
copy *.sfrm %cd%\BPBG_13_11_tv12\*.sfrm
copy *.sfrm %cd%\BPBG_8_6_tv12\*.sfrm

copy *.sfrm %cd%\RBG_23_21_tv18\*.sfrm
copy *.sfrm %cd%\RBG_18_16_tv18\*.sfrm
copy *.sfrm %cd%\RBG_13_11_tv18\*.sfrm
copy *.sfrm %cd%\RBG_8_6_tv18\*.sfrm

copy *.sfrm %cd%\BPBG_23_21_tv18\*.sfrm
copy *.sfrm %cd%\BPBG_18_16_tv18\*.sfrm
copy *.sfrm %cd%\BPBG_13_11_tv18\*.sfrm
copy *.sfrm %cd%\BPBG_8_6_tv18\*.sfrm

cd RBG_23_21_tv7\
runsaint.vbs
cd ..\RBG_18_16_tv7\
runsaint.vbs
cd ..\RBG_13_11_tv7\
runsaint.vbs
cd ..\RBG_8_6_tv7\
runsaint.vbs

cd ..\BPBG_23_21_tv7\
runsaint.vbs
cd ..\BPBG_18_16_tv7\
runsaint.vbs
cd ..\BPBG_13_11_tv7\
runsaint.vbs
cd ..\BPBG_8_6_tv7\
runsaint.vbs

cd ..\RBG_23_21_tv12\
runsaint.vbs
cd ..\RBG_18_16_tv12\
runsaint.vbs
cd ..\RBG_13_11_tv12\
runsaint.vbs
cd ..\RBG_8_6_tv12\
runsaint.vbs

cd ..\BPBG_23_21_tv12\
runsaint.vbs
cd ..\BPBG_18_16_tv12\
runsaint.vbs
cd ..\BPBG_13_11_tv12\
runsaint.vbs
cd ..\BPBG_8_6_tv12\
runsaint.vbs

cd ..\RBG_23_21_tv18\
runsaint.vbs
cd ..\RBG_18_16_tv18\
runsaint.vbs
cd ..\RBG_13_11_tv18\
runsaint.vbs
cd ..\RBG_8_6_tv18\
runsaint.vbs

cd ..\BPBG_23_21_tv18\
runsaint.vbs
cd ..\BPBG_18_16_tv18\
runsaint.vbs
cd ..\BPBG_13_11_tv18\
runsaint.vbs
cd ..\BPBG_8_6_tv18\
runsaint.vbs

cd ..
python twinsaintresults.py
del autosaint.py
del twinsaintresults.py

cd RBG_23_21_tv7\
del runsaint.vbs
cd ..\RBG_18_16_tv7\
del runsaint.vbs
cd ..\RBG_13_11_tv7\
del runsaint.vbs
cd ..\RBG_8_6_tv7\
del runsaint.vbs

cd ..\BPBG_23_21_tv7\
del runsaint.vbs
cd ..\BPBG_18_16_tv7\
del runsaint.vbs
cd ..\BPBG_13_11_tv7\
del runsaint.vbs
cd ..\BPBG_8_6_tv7\
del runsaint.vbs

cd ..\RBG_23_21_tv12\
del runsaint.vbs
cd ..\RBG_18_16_tv12\
del runsaint.vbs
cd ..\RBG_13_11_tv12\
del runsaint.vbs
cd ..\RBG_8_6_tv12\
del runsaint.vbs

cd ..\BPBG_23_21_tv12\
del runsaint.vbs
cd ..\BPBG_18_16_tv12\
del runsaint.vbs
cd ..\BPBG_13_11_tv12\
del runsaint.vbs
cd ..\BPBG_8_6_tv12\
del runsaint.vbs

cd ..\RBG_23_21_tv18\
del runsaint.vbs
cd ..\RBG_18_16_tv18\
del runsaint.vbs
cd ..\RBG_13_11_tv18\
del runsaint.vbs
cd ..\RBG_8_6_tv18\
del runsaint.vbs

cd ..\BPBG_23_21_tv18\
del runsaint.vbs
cd ..\BPBG_18_16_tv18\
del runsaint.vbs
cd ..\BPBG_13_11_tv18\
del runsaint.vbs
cd ..\BPBG_8_6_tv18\
del runsaint.vbs
cd ..