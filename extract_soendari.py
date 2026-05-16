import zipfile
import os
import xml.etree.ElementTree as ET

docx_path = "Soendari Batik and Art Gallery Malang.docx"
output_text_file = "soendari_text.txt"

try:
    with zipfile.ZipFile(docx_path, 'r') as zip_ref:
        xml_content = zip_ref.read('word/document.xml')
        root = ET.fromstring(xml_content)
        
        ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        text = []
        for para in root.findall('.//w:p', ns):
            para_text = "".join([node.text for node in para.findall('.//w:t', ns) if node.text])
            if para_text:
                text.append(para_text)
        
        with open(output_text_file, 'w', encoding='utf-8') as f:
            f.write("\n".join(text))
    print(f"Extracted text to {output_text_file}")
except Exception as e:
    print(f"Error: {e}")
