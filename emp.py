import sys
if len(sys.argv)==2:
 salary=sys.argv[0]
 bonus=sys.argv[1]
else:
 salary=50000
 bonus=salary*0.10
print("Employee salary:",salary)
print("bonus:",bonus)
total=salary+bonus
print("Total salary=",total)    
