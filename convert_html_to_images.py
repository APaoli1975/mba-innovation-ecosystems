"""
Convert HTML chart files to PNG and JPEG images using Playwright
This is a workaround for kaleido being blocked by group policy
"""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
import time

def convert_html_to_images(figures_dir="figures"):
    """
    Convert all HTML files in figures/ directory to PNG and JPEG
    """
    figures_path = Path(figures_dir)
    
    if not figures_path.exists():
        print(f"Error: {figures_dir} directory not found")
        return
    
    # Find all HTML files
    html_files = list(figures_path.rglob("*.html"))
    
    if not html_files:
        print(f"No HTML files found in {figures_dir}")
        return
    
    print(f"Found {len(html_files)} HTML files to convert")
    
    # Launch browser
    with sync_playwright() as p:
        print("Launching browser...")
        browser = p.chromium.launch(headless=True)
        # Increased viewport size for better text readability in exports
        page = browser.new_page(viewport={'width': 1920, 'height': 1080})
        
        for i, html_file in enumerate(html_files, 1):
            print(f"\n[{i}/{len(html_files)}] Processing: {html_file.name}")
            
            # Get output paths
            png_file = html_file.with_suffix('.png')
            jpg_file = html_file.with_suffix('.jpg')
            
            try:
                # Load HTML file
                file_url = f"file:///{html_file.absolute().as_posix()}"
                page.goto(file_url, wait_until='networkidle')
                
                # Wait for chart to render
                time.sleep(1)  # Give Plotly time to render
                
                # Take screenshots
                page.screenshot(path=str(png_file), full_page=False)
                print(f"  [OK] Saved PNG: {png_file.name}")
                
                page.screenshot(path=str(jpg_file), type='jpeg', quality=90, full_page=False)
                print(f"  [OK] Saved JPEG: {jpg_file.name}")
                
            except Exception as e:
                print(f"  [ERROR] Failed: {e}")
        
        browser.close()
    
    print(f"\n[SUCCESS] Conversion complete! Generated {len(html_files) * 2} image files")

if __name__ == "__main__":
    convert_html_to_images()
