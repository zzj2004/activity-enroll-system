from pathlib import Path
from docx import Document
from docx.shared import Inches

doc_path = Path(r'C:\Users\gongjunao\Desktop\活动报名审核系统\论文\基于FastAPI+Vue3技术的线上活动报名审核系统的设计与实现.docx')
diagrams = Path(r'C:\Users\gongjunao\Desktop\活动报名审核系统\论文\diagrams')
doc = Document(doc_path)

# Build text index
paras = [p.text.strip() for p in doc.paragraphs]

insert_map = {
    '2.2.1 功能描述与用例图': 'usecase_new.png',
    '3.1 系统结构设计': 'er_new.png',
    '4.2 核心功能设计': ['flow_activity.png', 'flow_enrollment.png', 'flow_review.png'],
}

def find_paragraph_index(text):
    for i, t in enumerate(paras):
        if t == text:
            return i
    return None

def insert_images_after(index, files):
    if index is None:
        return False
    p = doc.paragraphs[index]
    inserted = []
    for fname in files:
        fpath = diagrams / fname
        if not fpath.exists():
            continue
        new_p = doc.add_paragraph()
        p._element.addnext(new_p._element)
        run = new_p.add_run()
        run.add_picture(str(fpath), width=Inches(6.1))
        new_p.alignment = 1
        inserted.append(fname)
        # chain after newly inserted paragraph so order is preserved
        p = new_p
    return bool(inserted)

for title, fname in insert_map.items():
    idx = find_paragraph_index(title)
    if isinstance(fname, list):
        ok = insert_images_after(idx, fname)
    else:
        ok = insert_images_after(idx, [fname])
    print(f'{title}: index={idx}, inserted={ok}')

doc.save(doc_path)
print(f'saved {doc_path}')
