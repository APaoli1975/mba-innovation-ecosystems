with open(r'tab_methods_content.py', 'r', encoding='utf-8') as f:
    content = f.read()

with open(r'app.py', 'a', encoding='utf-8') as f:
    f.write(content)

print("Successfully appended Methodology & Tools tab content to app.py")
