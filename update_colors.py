import os
import glob

css_replacements = {
    '#a855f7': '#f97316',  # purple to orange
    '#ec4899': '#ef4444',  # pink to red
    '#f43f5e': '#dc2626',  # rose to dark red
    'rgba(168, 85, 247,': 'rgba(249, 115, 22,',
    'rgba(236, 72, 153,': 'rgba(239, 68, 68,',
    '#9333ea': '#ea580c',  # dark purple to dark orange
    '#db2777': '#b91c1c',  # dark pink to darker red
    '#c084fc': '#ffffff'   # light purple to white
}

jsx_replacements = {
    'purple-500': 'orange-500',
    'pink-500': 'red-500',
    'purple-400': 'white',
    'purple-900': 'red-900',
    'pink-400': 'red-300',
    'purple-300': 'orange-200'
}

src_dir = r'c:\Users\L shiva kumar\Downloads\SafePay-AI-main\SafePay-AI-main\fraudAI_Frontend_React\src'

# Update App.css
css_path = os.path.join(src_dir, 'App.css')
if os.path.exists(css_path):
    with open(css_path, 'r', encoding='utf-8') as f:
        css_content = f.read()
    for k, v in css_replacements.items():
        css_content = css_content.replace(k, v)
    with open(css_path, 'w', encoding='utf-8') as f:
        f.write(css_content)

# Update JSX files
jsx_files = glob.glob(os.path.join(src_dir, '**', '*.jsx'), recursive=True)
for path in jsx_files:
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    for k, v in jsx_replacements.items():
        content = content.replace(k, v)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

print("Replacement complete")
