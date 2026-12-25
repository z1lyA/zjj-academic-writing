import sys
import re
import zipfile
import xml.etree.ElementTree as ET


def audit_docx(path):
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    with zipfile.ZipFile(path) as z:
        tree = ET.fromstring(z.read("word/document.xml"))

    # 1. Check A4 page size (21.0 cm = 11906 dxa, 29.7 cm = 16838 dxa)
    pgSz = tree.find(".//w:pgSz", ns)
    w_dxa = int(pgSz.attrib.get(f"{{{ns['w']}}}w", 0)) if pgSz is not None else 0
    h_dxa = int(pgSz.attrib.get(f"{{{ns['w']}}}h", 0)) if pgSz is not None else 0
    is_a4 = abs(w_dxa - 11906) < 60 and abs(h_dxa - 16838) < 60

    paras = []
    for p in tree.findall(".//w:body/w:p", ns):
        txt = "".join(t.text for t in p.findall(".//w:t", ns) if t.text)
        if txt.strip():
            paras.append(txt.strip())

    # 2. Check raw markdown/latex artifacts and CN-EN manual spaces (excluding references)
    body_paras = [p for p in paras if not re.match(r"^\[\d+\]\s", p)]
    ref_paras = [p for p in paras if re.match(r"^\[\d+\]\s", p)]

    raw_md = [p[:60] for p in body_paras if "$" in p or "**" in p]
    cn_en_spaces = []
    for p in body_paras:
        if p.startswith(("图", "表")):
            continue
        m = re.findall(r"([\u4e00-\u9fff]\s+[A-Za-z0-9]|[A-Za-z0-9%]\s+[\u4e00-\u9fff])", p)
        if m:
            cn_en_spaces.extend(m)

    # 3. Check citation numbers in body+tables vs bibliography
    all_xml_text = "".join(t.text for t in tree.findall(".//w:t", ns) if t.text)
    body_only = "\n".join(body_paras)
    cited = set()
    for m in re.findall(r"\[(\d+(?:,\d+)*)\]", body_only):
        for n in m.split(","):
            cited.add(int(n))

    # 4. Check that all in-text citations in body and tables are superscript
    non_sup_cites = []
    cite_pat = re.compile(r"\[\d+(?:[,，\-–—]\s*\d+)*\]")
    for p in tree.findall(".//w:body//w:p", ns):
        ptxt = "".join(t.text for t in p.findall(".//w:t", ns) if t.text).strip()
        if not ptxt or re.match(r"^\[\d+\]\s", ptxt):
            continue
        for r in p.findall(".//w:r", ns):
            rtxt = "".join(t.text for t in r.findall(".//w:t", ns) if t.text)
            if not rtxt:
                continue
            matches = cite_pat.findall(rtxt)
            if matches:
                va = r.find(".//w:rPr/w:vertAlign", ns)
                val = va.attrib.get(f"{{{ns['w']}}}val") if va is not None else None
                if val != "superscript":
                    non_sup_cites.extend(matches)

    print(f"=== Audit: {path} ===")
    print(f"Page Size: w={w_dxa} dxa, h={h_dxa} dxa -> A4={is_a4}")
    print(f"Raw $ or ** leaks: {len(raw_md)} {raw_md[:3]}")
    print(f"Manual CN-EN/digit spaces in body: {len(cn_en_spaces)} {cn_en_spaces[:5]}")
    print(f"Body cited count={len(cited)}, Bibliography entries={len(ref_paras)}")
    print(f"Non-superscript in-text citations: {len(non_sup_cites)} {non_sup_cites[:10]}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python audit_docx.py <path.docx>")
        sys.exit(1)
    audit_docx(sys.argv[1])
