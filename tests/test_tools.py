import io, pytest
from tools import calculate_roi,retrieve,extract,reports
from docx import Document
from openpyxl import load_workbook

def test_roi(): assert calculate_roi(100,150)['roi_pct']==50

def test_invalid():
    with pytest.raises(ValueError): calculate_roi(0,100)

def test_search(): assert retrieve('software',[('source','software company')])[0]['source']=='source'

def test_empty(): assert retrieve('unknown',[])==[]

def test_extract(): assert extract('a.txt',b'hello')==[('a.txt','hello')]

def test_reports():
    a,b=reports('Demo','Summary',100,150); assert Document(io.BytesIO(a)).paragraphs[0].text=='Demo'; assert load_workbook(io.BytesIO(b)).active['B4'].value=='=(B3-B2)/B2'
