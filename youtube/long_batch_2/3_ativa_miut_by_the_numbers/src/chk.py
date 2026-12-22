import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import data as D
for y in D.Y: print(y,D.Y[y]['total_registered'],D.NAT[y].get('Portugal'),D.NAT[y].get('France',0),D.Y[y]['female'],D.Y[y]['male'],'%.2f'%D.WOM[y])
print(D.LONG); print(D.C26); print('after',D.AFTER,D.U['count'],D.LONGFIN,D.SS1, D.SR2)
# Women missing sex count vs registered; Legend 2026 share finishing after 2nd sunset unknown
