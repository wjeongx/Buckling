import sys
import openpyxl as oxl
import math as mth
from buckling.dnvrpc201 import unstiffened_panel
from tkinter import filedialog as fd

filetypes = (
        ('Excel files', '*.xlsm'),
        ('All files', '*.*')
    )

xlsfile = fd.askopenfilename( title='Open a Input Exel file', initialdir='./', filetypes=filetypes)

if xlsfile != '':
    wb = oxl.load_workbook(xlsfile, data_only=True)
else:
    print('파일이 선택되지 않았습니다.')
    sys.exit(0)
    
sht = wb['DNVRPC201']

mat = sht['B24'].value

fy =  sht['C24'].value
thk =  sht['D24'].value
l  = sht['E24'].value
s =  sht['F24'].value
sig_x =  sht['G24'].value
sig_y =  sht['H24'].value
tau = sht['I24'].value
tm = sht['K24'].value

pnl = unstiffened_panel(mat, thk, l, s, sig_x,  sig_y, tau, tm)
E, v = pnl.get_material_property(mat)
k = pnl.kapa(fy)
sht['M24'].value = k

kl = 5.34 + 4 *(s/l)**2 if l>=s else 5.34*(s/l)**2 + 4 
sht['F26'].value = kl

Lw = 0.795 * (s / thk) * mth.sqrt(fy / (E*kl))
Lp = 0.525 * ( s / thk) * mth.sqrt(fy / E)
sht['A26'].value = Lp

Lc = 1.1 * (s / thk) * mth.sqrt(fy / E)	
sht['B26'].value = Lc
sht['C26'].value = Lw

ha = max(0.05*s/thk - 0.75, 0.0)
Psd = 0.0
kp = 1.0 if Psd <= 2*mth.pow(thk/s,2)*fy else 1.0 - ha*(Psd/fy - 2*pow(thk/s,2))
sht['E26'].value = kp
mu = 0.21*(Lc-0.2)
sht['L24'].value = mu

cx = pnl.coefficient_Cx(fy)
ct = pnl.coefficient_Ct(fy)

sht['D26'].value = cx
sht['G26'].value = ct

ci = 1- s/(120*thk) if s/thk <= 120. else 0
sht['H26'].value = ci

sigx_rd = pnl.design_buckling_resistance_sigx_rd(fy)
sigy_rd = pnl.design_buckling_resistance_sigy_rd(Psd=0.0, fy = fy)
tau_rd = pnl.design_buckling_resistance_tau_rd(fy)
sht['I26'].value = sigx_rd
sht['J26'].value = sigy_rd
sht['K26'].value = tau_rd

uc = pnl.evaluation(fy)
sht['L26'].value = uc
sht['M26'].value ='=IF(L26<=1,"OK","NG")'

wb.save('DNVRPC201_input.xlsx')
