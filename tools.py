import math, io, csv, re
from pathlib import Path
from pypdf import PdfReader
from openpyxl import load_workbook, Workbook
from docx import Document
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def extract(name, data):
    ext=Path(name).suffix.lower(); stream=io.BytesIO(data)
    if ext=='.pdf': return [(f'{name} p.{i}',p.extract_text() or '') for i,p in enumerate(PdfReader(stream).pages,1)]
    if ext=='.xlsx':
        w=load_workbook(stream,read_only=True,data_only=True)
        return [(f'{name} / {s.title}', '\n'.join(' | '.join(str(v or '') if v is None else str(v) for v in r) for r in s.values)) for s in w]
    if ext=='.docx': return [(name,'\n'.join(p.text for p in Document(stream).paragraphs))]
    if ext in ('.txt','.csv'): return [(name,data.decode('utf-8-sig'))]
    raise ValueError('Unsupported file type')

def retrieve(query, documents, k=5):
    chunks=[{'source':source,'text':text[i:i+1400]} for source,text in documents for i in range(0,len(text),1200) if text[i:i+1400].strip()]
    if not chunks: return []
    try:
        x=TfidfVectorizer(stop_words='english').fit_transform([c['text'] for c in chunks]+[query]); scores=cosine_similarity(x[-1],x[:-1]).ravel()
    except ValueError: return []
    return [dict(chunks[i],score=round(float(scores[i]),3)) for i in scores.argsort()[::-1][:k] if scores[i]>0]

def calculate_roi(cost, annual_benefit):
    if not all(math.isfinite(v) for v in (cost,annual_benefit)) or cost<=0 or annual_benefit<0: raise ValueError('Positive finite cost and nonnegative finite benefit required')
    return {'cost':cost,'annual_benefit':annual_benefit,'net_benefit':annual_benefit-cost,'roi_pct':round((annual_benefit-cost)/cost*100,2)}

def reports(company, summary, cost, benefit):
    roi=calculate_roi(cost,benefit); d=Document(); d.add_heading(company,0); d.add_paragraph(summary); d.add_paragraph(f'Hypothetical scenario ROI: {roi["roi_pct"]}%'); a=io.BytesIO(); d.save(a)
    w=Workbook(); s=w.active; s.append(['Metric','Value']); s.append(['Cost',cost]); s.append(['Annual benefit',benefit]); s.append(['ROI','= (B3-B2)/B2'.replace(' ','')]); s['B4'].number_format='0.00%'; s.column_dimensions['A'].width=25; b=io.BytesIO(); w.save(b)
    return a.getvalue(),b.getvalue()
