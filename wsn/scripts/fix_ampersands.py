import os
import re

slides_dir = 'd:/proposals/proposals-main/tex/slides'
for fname in sorted(os.listdir(slides_dir)):
    if fname.endswith('.tex'):
        fpath = os.path.join(slides_dir, fname)
        with open(fpath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Replace unescaped & inside text blocks like \textbf{... & ...} or \color{...}{... & ...}
        # But leave alone \begin{tabular}, \end{tabular}, \begin{minipage}, tabular content &
        # Let's fix specific known unescaped & in titles/headings:
        content = content.replace('Critical MSME & Safety', r'Critical MSME \& Safety')
        content = content.replace('Commercial Potential & Scale-Up', r'Commercial Potential \& Scale-Up')
        content = content.replace('Management & Technical Leadership', r'Management \& Technical Leadership')
        content = content.replace('R&D', r'R\&D')
        
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(content)

print("Escaped & characters in slides directory.")
