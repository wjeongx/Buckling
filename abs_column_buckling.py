# ABS Buckling
import sys
import os, os.path
import openpyxl as oxl
import math as mth
from buckling.abs_bus import plate_pnels
from buckling.section_property import section_property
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
    
sht = wb['DNVCG0128']

sec_type = sht['D9'].value
if sec_type == 1:
    OD = sht['G8'].value
    t1 = sht['G9'].value
    sec = section_property(sec_type, OD, t1 )
elif sec_type == 2:
    H = sht['G8'].value
    B = sht['G9'].value
    t1 = sht['G10'].value
    t2 = sht['G11'].value
    sec = section_property(sec_type, H, B, t1, t2 )
elif sec_type == 3:
    H = sht['G8'].value
    B = sht['G9'].value
    t1 = sht['G10'].value
    t2 = sht['G11'].value
    NX = B/2; NY = H/2; SCX = NX; SCY = NY        
    sec = section_property(sec_type, H, B, t1, t2 )
else:
    SA = sht['G8'].value
    Ixx = sht['G9'].value
    Iyy = sht['G10'].value
    Isv = sht['G11'].value 
    Cwarp = sht['G12'].value
    NX = sht['G13'].value
    NY = sht['G14'].value
    SCX = sht['G15'].value 
    SCY = sht['G16'].value 
    sec = section_property(sec_type, SA, Ixx, Iyy, Isv, Cwarp, NX, NY, SCX, SCY )

lpil = sht['D10'].value
E = sht['D12'].value
v = sht['D13'].value
G = sht['D14'].value
fy = sht['D15'].value
k = sht['D17'].value
Axial_Force = sht['D16'].value
# Acceptance criteria
AC = sht['D18'].value

SEC_AREA = sec.Sectional_Area()
NX = sec.NX; NY = sec.NY; SCX = sec.SCX; SCY = sec.SCY

sht['E21'].value = SEC_AREA
sht['E22'].value = NX * 1e-1
sht['E23'].value = NY * 1e-1
sht['E24'].value = SCX * 1e-1
sht['E25'].value = SCY * 1e-1

Ixx = sec.INERTIA_IXX()
Iyy = sec.INERTIA_IYY()
kw = sec.gyration_radius()
Ipol = sec.INERTIA_POLAR()
Isv = sec.Venants_inertia_moment()
Cwarp = sec.Sectorial_inertia_moment()

sht['I21'].value = Ixx
sht['I22'].value = Iyy
sht['I23'].value = kw
sht['I24'].value = Ipol
sht['I25'].value = Isv
sht['I26'].value = Cwarp

# com_buck = clsbuckling(E, v, fy)
col_buck = column_buckling(E, v, fy, lpil, SEC_AREA, Ixx, Iyy, Isv, Cwarp, NX, NY, SCX, SCY)

fend = 1/k**2
sht['F30'].value = fend

zeta = col_buck.zeta()
sht['F31'].value = zeta

# Allowable buckling utilisation factor (DNV-RU-SHIP Pt.3 ch.9 Sec.1 [3.4])
if AC == 'AC-I':
    UFa = 0.65
else:
    UFa = 0.75
sht['F32'].value = UFa

# average axial compressive stress in the member, in N/mm
sig_av = Axial_Force*1000 / (SEC_AREA*100)

sht['F33'].value = sig_av

sig_EC = col_buck.elastic_column_buckling_stress(k)
sht['F35'].value = sig_EC

sig_CC = sig_EC if sig_EC <= 0.5*fy else (1-fy/(4*sig_EC))*fy

sht['F36'].value = sig_CC
UFC = sig_av / sig_CC
sht['F37'].value = UFC

sig_ET = col_buck.elastic_torsional_buckling_stress(k)
sht['F38'].value = sig_ET
sig_CT = sig_ET if sig_ET <= 0.5*fy else (1-fy/(4*sig_ET))*fy
sht['F39'].value = sig_CT
UTF = sig_av / sig_CT
sht['F40'].value = UTF

sig_ETF = col_buck.elastic_torsional_column_buckling_stress(k)
sht['F41'].value = sig_ETF
sig_CTF = sig_ETF if sig_ETF <= 0.5*fy else (1-fy/(4*sig_ETF))*fy
sht['F42'].value = sig_CTF
UFTF = sig_av / sig_CTF
sht['F43'].value = UFTF

eval = 'OK' if UFC <= UFa and UTF <= UFa and UFTF <= UFa else 'NG'
sht['F44'].value = eval

wb.save(xlsxfile)