import sys
# pip install openpyxl
import openpyxl as xl
from buckling.dnvrpc201 import unstiffened_panel
from tkinter import filedialog as fd

# pip install pyqt5
from PyQt5.QtWidgets import *
# QFileDialog, QApplication, QMainWindow, QMessageBox 
# , QAction, QFileDialog, QLabel, QVBoxLayout, QWidget
#def input_from_xl():
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
# from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.style import *
from docx.enum.text import WD_ALIGN_PARAGRAPH

def exec_unstiffened_panel_buckling(file_name):
    
    wb = xl.load_workbook(file_name, data_only=True)
    sht = wb['DNV-RP-C201']

    gm = sht['D23'].value
    tc = sht['D24'].value
    E = sht['B26'].value
    fy = sht['C26'].value
    thk = sht['D26'].value
    l = sht['E26'].value
    s = sht['F26'].value
    sigx = sht['G26'].value
    sigy = sht['H26'].value
    tauxy = sht['I26'].value

    thk = thk - tc

    print('type : ')
    
    bp = unstiffened_panel(fy, thk, l, s, sigx, sigy, tauxy)
    bp.gm = gm

    print(fy)
    print(thk)
    print(l)
    print(s)
    print(sigx)
    print(sigy)    
    print(tauxy)


    k = bp.kapa()
    Cx = bp.coefficient_Cx()
    Ct = bp.coefficient_Ct()
    sigxRd = bp.design_buckling_resistance_sigx_rd()
    sigyRd = bp.design_buckling_resistance_sigy_rd(0)
    tauRd = bp.design_buckling_resistance_tau_rd()
    UC = bp.evaluation()

    #############################################################
    from docx import Document
    doc = Document('Template.docx')
    ##############################################################
    Title = 'Unstiffend Panel Buckling'
    Rule = 'DNV RP C-201, 2023'

    # from docx.shared import Pt
    # from docx.shared import Inches, Cm
 
    sec = doc.sections[0]
    header = sec.header
    print(Title)
    header.tables[0].cell(0,1).text = Title + '\n according to ' + Rule
    header.tables[0].rows[0].cells[1].paragraphs[0].alignment = WD_TABLE_ALIGNMENT.CENTER
    header.tables[0].rows[0].cells[1].paragraphs[0].style = 'No Spacing'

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
    table.cell(1,1).text = f'{gm}'
    table.cell(0,2).text = 'σy\n(MPa)'
    table.cell(1,2).text = f'{fy}'
    table.cell(0,3).text = 'thk.\n(mm)'
    table.cell(1,3).text = f'{thk}'
    table.cell(0,4).text = 'σx\n(MPa)'
    table.cell(1,4).text = f'{sigx}'
    table.cell(0,5).text = 'σy\n(MPa)'
    table.cell(1,5).text = f'{sigy}'
    table.cell(0,6).text = 'τ\n(MPa)'
    table.cell(1,6).text = f'{tauxy}'
    # table.cell(0,8).text = 'C1'
    # table.cell(1,8).text = f'{C1}'
    # table.cell(0,9).text = 'C2'
    # table.cell(1,9).text = f'{C2}'
    table.style = 'Table Grid'


    for i in range(10):
        doc.tables[0].rows[0].cells[i].paragraphs[0].alignment = WD_TABLE_ALIGNMENT.CENTER
        doc.tables[0].rows[0].cells[i].paragraphs[0].style = 'No Spacing'
        doc.tables[0].rows[1].cells[i].paragraphs[0].alignment = WD_TABLE_ALIGNMENT.CENTER
        doc.tables[0].rows[1].cells[i].paragraphs[0].style = 'No Spacing'

    doc.add_paragraph()
    doc.add_heading('Result : Buckling Strength', 2)

    table = doc.add_table(rows=2, cols=10)
    # table.cell(0,0).text = 'μ'
    # table.cell(1,0).text = f'{ksx:.3f}'
    # table.cell(0,1).text = 'ksy'
    # table.cell(1,1).text = f'{ksy:.3f}'
    # table.cell(0,2).text = 'kst'
    # table.cell(1,2).text = f'{kst:.3f}'
    table.cell(0,2).text = 'Kapa'
    table.cell(1,2).text = f'{k:.3f}'

    if sigx >= 0. and sigy >= 0.:
        ci = 1- s/(120*thk) if s/thk <= 120. else 0
    else:
        ci = 1.0
                  
    table.cell(0,3).text = 'Ci\n(MPa)'
    table.cell(1,3).text = f'{ci:.3f}'
    table.cell(0,4).text = 'Cx\n(MPa)'
    table.cell(1,4).text = f'{Cx:.3f}'
    table.cell(0,5).text = 'Cτ\n(MPa)'
    table.cell(1,5).text = f'{Ct:.0f}'
    table.cell(0,6).text = 'σxRd\n(MPa)'
    table.cell(1,6).text = f'{sigxRd:.0f}'
    table.cell(0,7).text = 'σyRd\n(MPa)'
    table.cell(1,7).text = f'{sigyRd:.0f}'
    table.cell(0,8).text = 'τcRd\n(MPa)'
    table.cell(1,8).text = f'{tauRd:.0f}'
    table.cell(0,9).text = 'U.C'
    table.cell(1,9).text = f'{UC:.3f}'

    table.style = 'Table Grid'

    doc.save('Report.docx')


filetypes = (
        ('Excel files', '*.xlsm'),
        ('Excel files', '*.xlsx'),
        ('All files', '*.*')
    )

xlsfile = fd.askopenfilename( title='Open a Input Exel file', initialdir='./', filetypes=filetypes)

if xlsfile != '':
    exec_unstiffened_panel_buckling(xlsfile)

else:
    print('파일이 선택되지 않았습니다.')
    sys.exit(0)

