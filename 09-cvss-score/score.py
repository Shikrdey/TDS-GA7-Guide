"""CVSS 3.1 base score (Scope Unchanged) + rating. Edit the metrics and run."""
import math

AV = {"N":.85,"A":.62,"L":.55,"P":.20}
AC = {"L":.77,"H":.44}
PRU= {"N":.85,"L":.62,"H":.27}   # Scope Unchanged
UI = {"N":.85,"R":.62}
CIA= {"N":0,"L":.22,"H":.56}

# edit these to your bug:
av,ac,pr,ui,s,c,i,a = "A","L","N","N","U","L","L","N"

iss = 1 - (1-CIA[c])*(1-CIA[i])*(1-CIA[a])
impact = 6.42*iss                      # Scope Unchanged
expl = 8.22*AV[av]*AC[ac]*PRU[pr]*UI[ui]
base = 0 if impact <= 0 else math.ceil(min(impact+expl,10)*10)/10
rating = ("None" if base==0 else "Low" if base<4 else "Medium" if base<7 else "High" if base<9 else "Critical")
print(f"CVSS:3.1/AV:{av}/AC:{ac}/PR:{pr}/UI:{ui}/S:{s}/C:{c}/I:{i}/A:{a}  {base}  {rating}")
