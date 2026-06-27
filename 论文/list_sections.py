from pathlib import Path
from docx import Document

doc_path = Path(r'C:\Users\gongjunao\Desktop\活动报名审核系统\论文\基于FastAPI+Vue3技术的线上活动报名审核系统的设计与实现.docx')
doc = Document(doc_path)
for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if txt:
        print(f'{i}\t{txt}')
