"""
Test script to convert a single HTML file to PNG to debug the issue
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import time

html_file = Path("figures/tab0/population_density_comparison.html")

print(f"Testing conversion of: {html_file}")
print(f"File exists: {html_file.exists()}")
print(f"File size: {html_file.stat().st_size if html_file.exists() else 'N/A'}")

if html_file.exists():
    with sync_playwright() as p:
        print("Launching browser...")
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={'width': 1200, 'height': 800})
        
        file_url = f"file:///{html_file.absolute().as_posix()}"
        print(f"Loading: {file_url}")
        
        try:
            page.goto(file_url, wait_until='networkidle', timeout=10000)
            print("Page loaded successfully")
            
            time.sleep(2)
            
            png_file = html_file.with_suffix('.png')
            page.screenshot(path=str(png_file), full_page=False)
            print(f"Screenshot saved: {png_file}")
            
        except Exception as e:
            print(f"ERROR: {e}")
        finally:
            browser.close()
            print("Browser closed")
