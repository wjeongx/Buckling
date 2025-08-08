import sys
import os, os.path
import openpyxl as oxl
from buckling.dnvcg0128 import column_buckling
from buckling.section_property import section_property
from tkinter import filedialog as fd



# from PyQt5.QtWidgets import QApplication, QToolTip, QWidget, QPushButton, QFileDialog
# from PyQt5.QtGui import QIcon
# from PyQt5.QtGui import QFont
# from PyQt5.QtCore import QCoreApplication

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

xlsmfile = os.path.basename(xlsfile)
basefile, ext = os.path.splitext(xlsmfile)
docxfile = basefile + '.docx'
# print(basefile, ext)
# print(f'xlsfile = {xlsfile}')
# print(f'xlsmfile = {xlsmfile}')
# print(f'xlsxfile = {xlsxfile}')
# sys.exit(0)

sht = wb['Input']

Title = sht['D1'].value
Rule = sht['E4'].value
sub_title = sht['E3'].value

column_id = sht['D8'].value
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

BuckType = sht['D11'].value
lpil = sht['D10'].value
E = sht['D12'].value
v = sht['D13'].value
G = sht['D14'].value
fy = sht['D15'].value
k = sht['D17'].value
Axial_Force = sht['D16'].value
# Acceptance criteria
LoadScenario = sht['D18'].value

SEC_AREA = sec.Sectional_Area()
NX = sec.NX; NY = sec.NY; SCX = sec.SCX; SCY = sec.SCY

Ixx = sec.INERTIA_IXX()
Iyy = sec.INERTIA_IYY()
kw = sec.gyration_radius()
Ipol = sec.INERTIA_POLAR()
Isv = sec.Venants_inertia_moment()
Cwarp = sec.Sectorial_inertia_moment()
print(" 'test' ")

# com_buck = clsbuckling(E, v, fy)
col_buck = column_buckling(E, v, fy, lpil, SEC_AREA, Ixx, Iyy, Isv, Cwarp, NX, NY, SCX, SCY)

fend = 1/k**2

zeta = col_buck.zeta()

# Allowable buckling utilisation factor (DNV-RU-SHIP Pt.3 ch.9 Sec.1 [3.4])
if LoadScenario == 'AC-I' or LoadScenario == 'static' or LoadScenario == 'operating':
    UFa = 0.65
else:
    UFa = 0.75

# average axial compressive stress in the member, in N/mm
sig_av = Axial_Force*1000 / SEC_AREA

sig_EC = col_buck.elastic_column_buckling_stress(k)

sig_CC = sig_EC if sig_EC <= 0.5*fy else (1-fy/(4*sig_EC))*fy

UFC = sig_av / sig_CC

sig_ET = col_buck.elastic_torsional_buckling_stress(k)

sig_CT = sig_ET if sig_ET <= 0.5*fy else (1-fy/(4*sig_ET))*fy

UFT = sig_av / sig_CT


sig_ETF = col_buck.elastic_torsional_column_buckling_stress(k)

sig_CTF = sig_ETF if sig_ETF <= 0.5*fy else (1-fy/(4*sig_ETF))*fy

UFTC = sig_av / sig_CTF


# eval = 'OK' if UFC <= UFa and UTF <= UFa and UFTF <= UFa else 'NG'


from docx import Document
from docx.shared import Pt
from docx.shared import Inches, Cm
from docx.enum.style import *
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH

#############################################################
from docx import Document

# doc = Document('Template.docx')
doc = Document('Template.docx')
##############################################################
# # 머리말 추가
sec = doc.sections[0]
header = sec.header
header.tables[0].cell(0,1).text = Title + '\n according to ' + Rule
header.tables[0].rows[0].cells[1].paragraphs[0].alignment = WD_TABLE_ALIGNMENT.CENTER

header.tables[0].cell(1,1).text = sub_title
header.tables[0].rows[1].cells[1].paragraphs[0].alignment = WD_TABLE_ALIGNMENT.CENTER

#header.style = 'No Spacing'
#para.alignment = WD_ALIGN_PARAGRAPH.CENTER

#print(title + '\n according to DNV-CG-0128')
#header.tables[0].cell(0,1).text = title + '\n according to DNV-CG-0128'
#header.tables[0].cell(0,1).alignment = WD_ALIGN_PARAGRAPH.CENTER
# # 머리말에 테이블 추가
# table = header.add_table(2,3, Inches(6))
# table.style = 'Table Grid'
# # 테이블 셀 병합
# logo_cell = table.cell(0,0)
# logo_cell.merge(table.cell(1,0))
# # 테이블 셀에 이미지 추가
# para = logo_cell.add_paragraph(style = 'Normal')
# run = para.add_run()
# run.add_picture('./img/koms.png')

# table.cell(0,1).text = 'Column Buckling'
#############################################################

doc.add_heading('Column input', 2)

table = doc.add_table(rows=1, cols=2)
table.cell(0,0).add_paragraph(f'Column ID \t\t:\t {column_id}', style='Normal')
table.cell(0,0).add_paragraph(f'Column Length \t\t:\t {lpil} \t(m)')
table.cell(0,0).add_paragraph(f'Axial Force \t\t:\t {Axial_Force} \t(kN)')
table.cell(0,0).add_paragraph(f'Load Condition \t\t:\t {LoadScenario}')

Buckled = {'A':'A.png', 'B':'B.png', 'C':'C.png', 'D':'D.png', 'E':'E.png', 'F':'F.png'}
K1 = {'A':0.5, 'B':0.7, 'C':1.0, 'D':1.0, 'E':2.0, 'F':2.0}
K2 = {'A':0.65, 'B':0.8, 'C':1.2, 'D':1.0, 'E':2.1, 'F':2.0}

table.cell(0,0).add_paragraph(f'Theoretical K \t\t:\t {K1[BuckType]}')
table.cell(0,0).add_paragraph(f'Recom. Design K \t:\t {K2[BuckType]}')

para = table.cell(0,1).add_paragraph()
para.add_run().add_picture('./img/'+Buckled[BuckType], height = Inches(1.8))
para.alignment = WD_ALIGN_PARAGRAPH.CENTER
### Material ###
doc.add_paragraph()
doc.add_heading('Material', 2)

p = doc.add_paragraph('Elasitic modulus(E) \t\t:\t'); p.add_run(f'{E}\t\t N/mm'); p1 = p.add_run('2'); p1.font.superscript = True
p = doc.add_paragraph('Poisson ratio(v) \t\t\t:\t'); p.add_run(str(v))
p = doc.add_paragraph('Shear modulus(G) \t\t:\t'); p.add_run(f'{int(G)}\t\t N/mm'); p1 = p.add_run('2'); p1.font.superscript = True
p = doc.add_paragraph('Minimum yield stress()' + '\t\t:\t'); p.add_run(f'{fy}\t\t N/mm'); p1 = p.add_run('2'); p1.font.superscript = True
p.add_run('\n')
####### Section Description ###############
s_sec_type = {1: 'Cylinderical', 2: 'Box', 3:'I', 4:'General'}

doc.add_heading(f'Section Description : {s_sec_type[sec_type]} Section', 2)
table = doc.add_table(rows=6, cols=2)

img_cell = table.cell(0,0)
img_cell.merge(table.cell(1,0))
img_cell.merge(table.cell(2,0))
img_cell.merge(table.cell(3,0))
img_cell.merge(table.cell(4,0))
img_cell.merge(table.cell(5,0))

para = img_cell.add_paragraph()
run = para.add_run()
run.add_picture(f'./img/{s_sec_type[sec_type]}_section.png')

para.alignment = WD_ALIGN_PARAGRAPH.CENTER

if sec_type == 1:
    table.cell(1, 1).text = f'OD \t=\t{OD}\tmm'
    table.cell(2, 1).text = f't \t=\t{t1}\tmm'
elif sec_type == 2:
    table.cell(1, 1).text = f'H \t=\t{H}\tmm'
    table.cell(2, 1).text = f'B \t=\t{B}\tmm'
    table.cell(3, 1).text = f't1 \t=\t{t1}\tmm'
    table.cell(4, 1).text = f't2 \t=\t{t2}\tmm'
elif sec_type == 3:
    table.cell(1, 1).text = f'H \t=\t{H}\tmm'
    table.cell(2, 1).text = f'B \t=\t{B}\tmm'
    table.cell(3, 1).text = f't1 \t=\t{t1}\tmm'
    table.cell(4, 1).text = f't2 \t=\t{t2}\tmm'

# doc.tables[0].rows[0].cells[1].paragraphs[0].alignment = WD_TABLE_ALIGNMENT.CENTER    
p = doc.add_paragraph()
p = doc.add_paragraph('Sectional Area \t\t\t\t:\t\t'); p.add_run(f'{int(SEC_AREA)} \t\t\tmm'); p1 = p.add_run('2'); p1.font.superscript = True
p = doc.add_paragraph('Nutural Axis(NA-X) \t\t\t:\t\t'); p.add_run(f'{int(NX*1e-1)} \t\t\tcm')
p = doc.add_paragraph('Nutural Axis(NA-Y) \t\t\t:\t\t'); p.add_run(f'{int(NY*1e-1)} \t\t\tcm')
p = doc.add_paragraph('Shear Center(SC-X) \t\t\t:\t\t'); p.add_run(f'{int(SCX*1e-1)} \t\t\tcm')
p = doc.add_paragraph('Shear Center(SC-Y) \t\t\t:\t\t'); p.add_run(f'{int(SCY*1e-1)} \t\t\tcm')
p = doc.add_paragraph('Inertia Moment Ixx \t\t\t:\t\t'); p.add_run(f'{Ixx:.3e} \t\tcm'); p1 = p.add_run('4'); p1.font.superscript = True
p = doc.add_paragraph('Inertia Moment Iyy \t\t\t:\t\t'); p.add_run(f'{Iyy:.3e} \t\tcm'); p1 = p.add_run('4'); p1.font.superscript = True
p = doc.add_paragraph('Inertia Moment Polar \t\t\t:\t\t'); p.add_run(f'{Ipol:.3e} \t\tcm'); p1 = p.add_run('4'); p1.font.superscript = True
p = doc.add_paragraph('Radius of gyration \t\t\t:\t\t'); p.add_run(f'{int(kw)} \t\t\tcm'); p1 = p.add_run('4'); p1.font.superscript = True
p = doc.add_paragraph('Venant’s  inertia moment \t\t:\t\t'); p.add_run(f'{Isv:.3e} \t\tcm'); p1 = p.add_run('4'); p1.font.superscript = True
p = doc.add_paragraph('Sectorial inertia moment \t\t\t:\t\t'); p.add_run(f'{Cwarp} \t\t\tcm'); p1 = p.add_run('6'); p1.font.superscript = True

p.add_run('\n')
doc.add_heading('Result', 2)
print(UFa)
p = doc.add_paragraph('Loading Condition\t\t\t:\t\t'); p.add_run(f'{LoadScenario}')
p = doc.add_paragraph('End Constraint Factor\t\t\t:\t\t'); p.add_run(f'{fend}')
p = doc.add_paragraph('Coefficient Zeta ( z )\t\t\t:\t\t'); p.add_run(f'{zeta}')
p = doc.add_paragraph('Allowable Utilisation Factor\t\t:\t\t'); p.add_run(f'{UFa}')
p = doc.add_paragraph('Axial Compressive Stress\t\t\t:\t\t'); p.add_run(f'{sig_av:.0f} \t\t\t N/mm'); p1 = p.add_run('2'); p1.font.superscript = True

p = doc.add_paragraph('Compressive Buckling Stress\t\t:\t\t'); p.add_run(f'{sig_EC:.0f} \t\t\t N/mm'); p1 = p.add_run('2'); p1.font.superscript = True
p = doc.add_paragraph('Critical buckling stress\t\t\t:\t\t'); p.add_run(f'{sig_CC:.0f} \t\t\t N/mm'); p1 = p.add_run('2'); p1.font.superscript = True
p = doc.add_paragraph('Utilisation Factor\t\t\t\t:\t\t'); p.add_run(f'{UFC:.3f}')

# p = doc.add_paragraph('Torsional buckling stress\t\t\t:\t\t'); p.add_run(f'{sig_ET:.0f} \t\t\t N/mm'); p1 = p.add_run('2'); p1.font.superscript = True
# p = doc.add_paragraph('Critical buckling stres\t\t\t:\t\t'); p.add_run(f'{sig_CT:.0f} \t\t\t N/mm'); p1 = p.add_run('2'); p1.font.superscript = True
# p = doc.add_paragraph('Utilisation Factor\t\t\t\t:\t\t'); p.add_run(f'{UFT:.3f}')

# p = doc.add_paragraph('Torsional column/buckling stress\t\t:\t\t'); p.add_run(f'{sig_ETF:.0f} \t\t\t N/mm'); p1 = p.add_run('2'); p1.font.superscript = True
# p = doc.add_paragraph('Critical buckling stress\t\t\t:\t\t'); p.add_run(f'{sig_CTF:.0f} \t\t\t N/mm'); p1 = p.add_run('2'); p1.font.superscript = True
# p = doc.add_paragraph('Utilisation Factor\t\t\t\t:\t\t'); p.add_run(f'{UFTC:.3f}')

doc.save(docxfile)

# # Add a paragraph
# p1 = doc.add_paragraph()
# p1.add_run('This is the first paragraph.')

# # Add another paragraph, which will create a blank line
# p2 = doc.add_table(2, 2)
# p3 = p2.cell(0,0).add_paragraph()
# p3.add_run('This is the second paragraph.')

# # Remove the blank line by setting the spacing after the first paragraph to zero
# p1.paragraph_format.space_after = Pt(0)

# doc.save('my_doc.docx')

# sys.exit()

#doc = Document('Template.docx')

#no_spacing_style = doc.styles.add_style('NoSpacing', WD_STYLE_TYPE.PARAGRAPH)
#no_spacing_style.base_style = doc.styles['Normal']

# Set the spacing properties to zero
#no_spacing_style.paragraph_format.space_before = Pt(0)
#no_spacing_style.paragraph_format.space_after = Pt(0)

doc1 = Document()
# ====================================================
for style in doc1.styles:
#    if style.type == WD_STYLE_TYPE.TABLE:
    print(style.name)
# sys.exit()
##############################################################
# # 머리말 추가
# sec = doc.sections[0]
# header = sec.header
# # 머리말에 테이블 추가
# table = header.add_table(2,3, Inches(6))
# table.style = 'Table Grid'
# # 테이블 셀 병합
# logo_cell = table.cell(0,0)
# logo_cell.merge(table.cell(1,0))
# # 테이블 셀에 이미지 추가
# para = logo_cell.add_paragraph(style = 'Normal')
# run = para.add_run()
# run.add_picture('./img/koms.png')

# table.cell(0,1).text = 'Column Buckling'
#############################################################












# doc = Document()
# p = doc.add_paragraph(style='Normal')
# p.add_run('Hello, world!')

# doc.save('test.docx')

# doc = Document()



# doc = Document()



# # 테이블 셀 간격 조절
# table.cols[1].cell[0].height = Inches(2)
# table.rows[0].cells[0].width = Inches(0)





# para = header.add_paragraph()
# run = para.add_run()
# run.add_table(3,3)
# run.add_picture('./img/koms.png')
# table = run.add_table(3,3)
#paragraphs[0]

#add_table(3,1,0.1)
#para.cell(0,0).text = "My Head"
#add_paragraph()
#para.add_table(3,1)
#add.cell(0,0).text = 'Title of my document'
# table = doc.add_table(3,1)

    #'docx_template.docx')

# doc.add_heading('Column input', 1)

# doc1 = Document()
# doc1.add_heading('DNVRPC201', 0)
# # 2행 3열의 표 만들기
# table = doc1.add_table(rows = 2, cols = 3)

# # 만든 표의 스타일을 가장 기본 스타일인 'Table Grid'로 설정
# table.style = doc1.styles['Table Grid']

# # 저장
# doc1.save('report2.docx')
#doc.add_heading('Column Input', 1)

#grid_t_style = doc.styles['Table Grid']
# table = doc.add_table(2,5) # ,grid_t_style)
# for r in range(len(table.rows)):
#     row = table.rows[r]
#     for c in range(len(row.cells)):
#         cell = row.cells[c]
#         cell.text = str.format("{0},{1}",r,c)


# run = para.add_run(f'Column ID \t:\t {column_id}')
# #table.style = 'Table Grid'
# # table.styles = 'Table Grid'
# # WD_STYLE_TYPE.TABLE
# table.cell(0,0).text = 'Column ID'; table.cell(0,1).text = column_id
# table.cell(1,0).text = 'Column Length'; table.cell(1,1).text = str(lpil) + '\t\tm' 
# table.cell(2,0).text = 'Axial Force'; table.cell(2,1).text = str(Axial_Force) + '\t\tkN'
# table.cell(3,0).text = 'Load Condition'; table.cell(3,1).text = AC


#p.paragraphs.text = True
# doc.paragraphs[2].bold = True
# doc.paragraphs[3].bold = True
# doc.paragraphs[4].bold = True
# grid_t_style = doc.styles["Table Grid"]
# table = doc.add_table(rows=4, cols=3)
# #table.style = 'Table Grid'
# # table.styles = 'Table Grid'
# # WD_STYLE_TYPE.TABLE
# table.cell(0,0).text = 'Column ID'; table.cell(0,1).text = column_id
# table.cell(1,0).text = 'Column Length'; table.cell(1,1).text = str(lpil) + '\t\tm' 
# table.cell(2,0).text = 'Axial Force'; table.cell(2,1).text = str(Axial_Force) + '\t\tkN'
# table.cell(3,0).text = 'Load Condition'; table.cell(3,1).text = AC
#table.cell(4,0).text = 'Buckle Type'; table.cell(4,1).text = BuckType
#table.cell(5,0).text = 'Effective Length Facctor'; table.cell(5,1).text = str(k)

# img_cell = table.cell(0,2)
# img_cell.merge(table.cell(1,2))
# img_cell.merge(table.cell(2,2))
# img_cell.merge(table.cell(3,2))
# img_cell.text = 'Bcukled Shape'

# img_cell = table.cell(0,2)
# img_cell.merge(table.cell(1,2))
# img_cell.merge(table.cell(2,2))
# img_cell.merge(table.cell(3,2))
# para = img_cell.add_paragraph()
# run = para.add_run()

# run.add_picture('./img/'+Buckled[BuckType], height = Inches(1.5))
#run.add_run(f'Theoretical K = {K1[BuckType]}')
#run.add_run(f'Design K = {K2[BuckType]}')
# table.style = 'Table Grid'
# p = doc.add_paragraph('Column ID \t\t: \t'); p.add_run(column_id)
# p = doc.add_paragraph('Column Length \t\t: \t'); p.add_run(str(lpil) + '\t\tm')
# p = doc.add_paragraph('Axial Force \t\t: \t'); p.add_run(str(Axial_Force) + '\t\tkN')
# p = doc.add_paragraph('Load condition \t\t: \t'); p.add_run(AC)
# p = doc.add_paragraph('Buckling type \t\t: \t'); p.add_run(BuckType)
# p = doc.add_paragraph('Effective length factor \t: \t'); p.add_run(str(k))



# # p.add_run('bold').bold = True






