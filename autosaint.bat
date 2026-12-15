@echo off

set /p "istwin=Is this a twin (y/n)? "

if %istwin%==y (
copy c:\frames\guest\autosaint\files\runtwinsaint.bat runtwinsaint.bat
runtwinsaint.bat
)


if %istwin%==n (
copy c:\frames\guest\autosaint\files\runautosaint.bat runautosaint.bat
runautosaint.bat
)
