"""Render all PDF pages and contact sheets; record extraction/layout diagnostics."""
from pathlib import Path
import json,hashlib,re
import pymupdf
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[1]
pdf=ROOT/"output"/"pdf"/"markov-ring-endpoint-cones.pdf"
out=ROOT/"output"/"rendered";out.mkdir(parents=True,exist_ok=True)
doc=pymupdf.open(pdf)
report={"pdf":"output/pdf/markov-ring-endpoint-cones.pdf",
        "sha256":hashlib.sha256(pdf.read_bytes()).hexdigest(),"pages":[]}
page_images=[]
alltext=[]
for i,page in enumerate(doc):
    img_path=out/f"page-{i+1:02d}.png"
    page.get_pixmap(matrix=pymupdf.Matrix(1.7,1.7),alpha=False).save(img_path)
    page_images.append(img_path)
    text=page.get_text();alltext.append(text)
    outside=[]
    for block in page.get_text("blocks"):
        x0,y0,x1,y1=block[:4]
        if x0<-.5 or y0<-.5 or x1>page.rect.width+.5 or y1>page.rect.height+.5:
            outside.append([x0,y0,x1,y1])
    report["pages"].append({"page":i+1,"characters":len(text),
        "replacement_characters":text.count("\ufffd"),"out_of_page_blocks":outside,
        "unresolved_references":len(re.findall(r"\?\?|\[\?\]",text))})
try:font=ImageFont.truetype("arial.ttf",18)
except OSError:
    try:font=ImageFont.truetype("DejaVuSans.ttf",18)
    except OSError:font=ImageFont.load_default()
for batch in range((len(page_images)+11)//12):
    selected=page_images[batch*12:(batch+1)*12]
    cols=3;rows=(len(selected)+2)//3
    sheet=Image.new("RGB",(cols*330,rows*490),"#e8e9ec")
    draw=ImageDraw.Draw(sheet)
    for j,p in enumerate(selected):
        im=Image.open(p).convert("RGB");im.thumbnail((310,450))
        x=(j%cols)*330+10;y=(j//cols)*490+28
        sheet.paste(im,(x,y))
        draw.text((x,y-24),f"Page {batch*12+j+1}",fill="#202020",font=font)
    sheet.save(out/f"contact-{batch+1:02d}.png")
(ROOT/"tmp"/"paper_text.txt").write_text("\n\n".join(alltext),encoding="utf8")
report["page_count"]=len(doc)
report["total_out_of_page_blocks"]=sum(len(p["out_of_page_blocks"]) for p in report["pages"])
report["total_replacement_characters"]=sum(p["replacement_characters"] for p in report["pages"])
report["total_unresolved_references"]=sum(p["unresolved_references"] for p in report["pages"])
(ROOT/"audit"/"pdf_qa.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf8")
print(json.dumps({k:v for k,v in report.items() if k!="pages"},indent=2))
