import os
import re

slides_dir = 'd:/proposals/proposals-main/VTOL/tex/slides'
for fname in sorted(os.listdir(slides_dir)):
    if fname.endswith('.tex'):
        fpath = os.path.join(slides_dir, fname)
        with open(fpath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Replace unescaped & inside text blocks like \textbf{... & ...}
        # But skip \begin{tabular} or \end{tabular} table alignment &
        lines = content.split('\n')
        new_lines = []
        in_tabular = False
        for line in lines:
            if '\\begin{tabular}' in line:
                in_tabular = True
            elif '\\end{tabular}' in line:
                in_tabular = False
            
            if not in_tabular:
                # Replace unescaped ampersand
                # Avoid replacing already escaped \&
                line = re.sub(r'(?<!\\)&', r'\&', line)
            new_lines.append(line)
            
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write('\n'.join(new_lines))

print("Successfully escaped all non-tabular ampersands in VTOL slide TeX files.")
