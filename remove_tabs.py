with open(r'c:\Users\wsap15\.gemini\antigravity\scratch\mba_analysis\app.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Keep only the first 2322 lines  
lines_to_keep = lines[:2322]

with open(r'c:\Users\wsap15\.gemini\antigravity\scratch\mba_analysis\app.py', 'w', encoding='utf-8') as f:
    f.writelines(lines_to_keep)

print("Successfully removed tab_paper and tab_technical content.")
print(f"File now has {len(lines_to_keep)} lines (was {len(lines)} lines)")
