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
    
sht = wb['Unstiffened_Panel']

Title = sht['D1'].value
Rule = sht['I4'].value

mat = sht['B24'].value
fy =  sht['C24'].value
thk =  sht['D24'].value
l  = sht['E24'].value
s =  sht['F24'].value
sig_x =  sht['G24'].value
sig_y =  sht['H24'].value
tau = sht['I24'].value
C1 =  sht['J24'].value
C2 =  sht['K24'].value
eta = sht['L24'].value
lc = sht['M24'].value

# plate_pnels.kapa = 1.0
pnl = plate_pnels(mat, fy, thk, l, s, sig_x, sig_y, tau, C1, C2, eta)

ksx = pnl.boudary_dependent_constant_ksx()
ksy = pnl.boudary_dependent_constant_ksy()
kst = (4.0*(s/l)**2+ 5.34)*C1

sht['C26'].value = ksx
sht['D26'].value = ksy
sht['E26'].value = kst

sigex = pnl.euler_buckling_stress(ksx)
sigey = pnl.euler_buckling_stress(ksy)
taue = pnl.euler_buckling_stress(kst)

sht['F26'].value = sigex
sht['G26'].value = sigey
sht['H26'].value = taue

sigcx = pnl.critical_buckling_stress(ksx, fy)
sigcy = pnl.critical_buckling_stress(ksy, fy)
tauc = pnl.critical_buckling_stress(kst, fy/mth.sqrt(3))

sht['I26'].value = sigcx
sht['J26'].value = sigcy
sht['K26'].value = tauc

uc = pnl.evaluation()
sht['L26'].value = uc
sht['M26'].value ='=IF(L26<=1,"OK","NG")'

# sht['B28'].value =  (s/thk)*mth.sqrt(fy/pnl.E)
sht['D28'].value = Cx = pnl.Coefficient_Cx()
sht['E28'].value = Cy = pnl.Coefficient_Cy()
sht['I28'].value = sigux = pnl.ultimate_critical_stress_ux()
sht['J28'].value = siguy = pnl.ultimate_critical_stress_uy()
sht['K28'].value = tauu = pnl.ultimate_critical_stress_ut()

sht['L28'].value = usc = pnl.ultimate_strength_check()
sht['M28'].value = '=IF(L28<=1,"OK","NG")'

# sht['C30'].value = pnl.f0
xlsmfile = os.path.basename(xlsfile)
basefile, ext = os.path.splitext(xlsmfile)
xlsxfile = basefile + '.xlsx'
# print(basefile, ext)
# print(f'xlsfile = {xlsfile}')
# print(f'xlsmfile = {xlsmfile}')
# print(f'xlsxfile = {xlsxfile}')
# sys.exit(0)

wb.save(xlsxfile)

from docx import Document
from docx.shared import Pt
from docx.shared import Inches, Cm
from docx.enum.style import *
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH

#############################################################
from docx import Document

doc = Document('Template.docx')

##############################################################
# # 머리말 추가
# sec = doc.sections[0]
# header = sec.header
# header.tables[0].cell(0,1).text = Title + '\n according to ' + Rule
# header.tables[0].rows[0].cells[1].paragraphs[0].alignment = WD_TABLE_ALIGNMENT.CENTER

# header.tables[0].cell(1,1).text = sub_title
# header.tables[0].rows[1].cells[1].paragraphs[0].alignment = WD_TABLE_ALIGNMENT.CENTER

sec = doc.sections[0]
header = sec.header
print(Title)
header.tables[0].cell(0,1).text = Title + '\n according to ' + Rule
header.tables[0].rows[0].cells[1].paragraphs[0].alignment = WD_TABLE_ALIGNMENT.CENTER
header.tables[0].rows[0].cells[1].paragraphs[0].style = 'No Spacing'
# header.tables[0].cell(1,1).text = sub_title
# header.tables[0].rows[1].cells[1].paragraphs[0].alignment = WD_TABLE_ALIGNMENT.CENTER
for style in doc.styles:
    if style.type == WD_STYLE_TYPE.TABLE:
        print(style.name)

img = doc.add_paragraph()
img.add_run().add_picture('./img/unstiffened_panel_buckling.png')
img.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_heading('Buckling Panel input', 2)

table = doc.add_table(rows=2, cols=10)
table.cell(0,0).text = 'PID'
table.cell(1,0).text = ''
table.cell(0,1).text = 'Material'
table.cell(1,1).text = mat
table.cell(0,2).text = 'σ0\n(MPa)'
table.cell(1,2).text = f'{fy}'
table.cell(0,3).text = 'thk.\n(mm)'
table.cell(1,3).text = f'{thk}'
table.cell(0,4).text = 'Loading Condition'   # η
table.cell(1,4).text = f'{lc}'
table.cell(0,5).text = 'σx\n(MPa)'
table.cell(1,5).text = f'{sig_x}'
table.cell(0,6).text = 'σy\n(MPa)'
table.cell(1,6).text = f'{sig_y}'
table.cell(0,7).text = 'τ\n(MPa)'
table.cell(1,7).text = f'{tau}'
table.cell(0,8).text = 'C1'
table.cell(1,8).text = f'{C1}'
table.cell(0,9).text = 'C2'
table.cell(1,9).text = f'{C2}'
table.style = 'Table Grid'

for i in range(10):
    doc.tables[0].rows[0].cells[i].paragraphs[0].alignment = WD_TABLE_ALIGNMENT.CENTER
    doc.tables[0].rows[0].cells[i].paragraphs[0].style = 'No Spacing'
    doc.tables[0].rows[1].cells[i].paragraphs[0].alignment = WD_TABLE_ALIGNMENT.CENTER
    doc.tables[0].rows[1].cells[i].paragraphs[0].style = 'No Spacing'

doc.add_paragraph()
doc.add_heading('Result : Buckling Strength', 2)

table = doc.add_table(rows=2, cols=10)
table.cell(0,0).text = 'ksx'
table.cell(1,0).text = f'{ksx:.3f}'
table.cell(0,1).text = 'ksy'
table.cell(1,1).text = f'{ksy:.3f}'
table.cell(0,2).text = 'kst'
table.cell(1,2).text = f'{kst:.3f}'
table.cell(0,3).text = 'σex\n(MPa)'
table.cell(1,3).text = f'{sig_x:.0f}'
table.cell(0,4).text = 'σey\n(MPa)'
table.cell(1,4).text = f'{sig_y:.0f}'
table.cell(0,5).text = 'τe\n(MPa)'
table.cell(1,5).text = f'{taue:.0f}'
table.cell(0,6).text = 'σcx\n(MPa)'
table.cell(1,6).text = f'{sigcx:.0f}'
table.cell(0,7).text = 'σcy\n(MPa)'
table.cell(1,7).text = f'{sigcy:.0f}'
table.cell(0,8).text = 'τc\n(MPa)'
table.cell(1,8).text = f'{tauc:.0f}'
table.cell(0,9).text = 'U.C'
table.cell(1,9).text = f'{uc:.3f}'

table.style = 'Table Grid'

for i in range(10):
    doc.tables[1].rows[0].cells[i].paragraphs[0].alignment = WD_TABLE_ALIGNMENT.CENTER
    doc.tables[1].rows[0].cells[i].paragraphs[0].style = 'No Spacing'
    doc.tables[1].rows[1].cells[i].paragraphs[0].alignment = WD_TABLE_ALIGNMENT.CENTER
    doc.tables[1].rows[1].cells[i].paragraphs[0].style = 'No Spacing'

doc.add_paragraph()
doc.add_heading('Result : Ultimate Strength', 2)

table = doc.add_table(rows=2, cols=6)
table.cell(0,0).text = 'Cx'
table.cell(1,0).text = f'{Cx:.3f}'
table.cell(0,1).text = 'Cy'
table.cell(1,1).text = f'{Cy:.3f}'
table.cell(0,2).text = 'σux\n(MPa)'
table.cell(1,2).text = f'{sigux:.0f}'
table.cell(0,3).text = 'σuy\n(MPa)'
table.cell(1,3).text = f'{siguy:.0f}'
table.cell(0,4).text = 'τc\n(MPa)'
table.cell(1,4).text = f'{tauu:.0f}'
table.cell(0,5).text = 'U.C'
table.cell(1,5).text = f'{usc:.3f}'

table.style = 'Table Grid'

for i in range(6):
    doc.tables[2].rows[0].cells[i].paragraphs[0].alignment = WD_TABLE_ALIGNMENT.CENTER
    doc.tables[2].rows[0].cells[i].paragraphs[0].style = 'No Spacing'
    doc.tables[2].rows[1].cells[i].paragraphs[0].alignment = WD_TABLE_ALIGNMENT.CENTER
    doc.tables[2].rows[1].cells[i].paragraphs[0].style = 'No Spacing'


# cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
# table.paragraphs.alignment = WD_TABLE_ALIGNMENT.CENTER
# .cells[1].paragraphs[0].alignment = WD_TABLE_ALIGNMENT.CENTER

# table = doc.add_table(rows=13, cols=3)
# # table.style = 'No Sapcing'
# #table.cell(0,0).add_paragraph(f'Panel ID \t\t:\t {column_id}')
# table.cell(1,0).text = 'Elastic Modulus'
# table.cell(2,0).text = 'Minimum yield stress(σ0)'
# table.cell(3,0).text = 'Panel Thickness'
# table.cell(4,0).text = 'Panel Span'
# table.cell(5,0).text = 'Panel Space'
# # table.cell(6,0).text = f'Load Conditions \t\t:\t {AC}')
# table.cell(7,0).text = 'Usage Factor(η)'
# table.cell(8,0).text = 'Panel Stress(σx)'
# table.cell(9,0).text = 'Panel Stress(σy'
# table.cell(10,0).text = 'Panel Stress(τxy)'
# table.cell(11,0).text = 'C1'
# table.cell(12,0).text = 'C2'
# table.style = 'Table Grid'

doc.save('Report.docx')
# Buckled = {'A':'A.png', 'B':'B.png', 'C':'C.png', 'D':'D.png', 'E':'E.png', 'F':'F.png'}
# K1 = {'A':0.5, 'B':0.7, 'C':1.0, 'D':1.0, 'E':2.0, 'F':2.0}
# K2 = {'A':0.65, 'B':0.8, 'C':1.2, 'D':1.0, 'E':2.1, 'F':2.0}

# table.cell(0,0).add_paragraph(f'Theoretical K \t\t:\t {K1[BuckType]}')
# table.cell(0,0).add_paragraph(f'Recom. Design K \t:\t {K2[BuckType]}')

# para = table.cell(0,1).add_paragraph()
# para.add_run().add_picture('./img/'+Buckled[BuckType], height = Inches(1.8))
# para.alignment = WD_ALIGN_PARAGRAPH.CENTER