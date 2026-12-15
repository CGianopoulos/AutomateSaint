Set objShell = CreateObject("WScript.Shell")
objShell.run("saint")
WScript.Sleep 100
objShell.SendKeys "i{ENTER}"
WScript.Sleep 100
objShell.SendKeys "!{ENTER}"
WScript.Sleep 2.0*60*1000
objShell.SendKeys "{ENTER}"
WScript.Sleep 1000
objShell.SendKeys "^{c}"
