#!/usr/bin/env python3
"""
Clean archived HTML files - Remove Wayback Machine wrappers and fix paths
Usage: python clean.py --source source/html/ --output restored/
"""

import argparse
import os
import re
from pathlib import Path
from bs4 import BeautifulSoup


class HTMLCleaner:
    """Clean HTML files from Wayback Machine"""
    
    def __init__(self, source_dir, output_dir):
        self.source_dir = source_dir
        self.output_dir = output_dir
        self.cleaned = 0
        self.failed = 0
        
        os.makedirs(output_dir, exist_ok=True)
    
    def clean_file(self, filepath):
        """Clean a single HTML file"""
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                html = f.read()
            
            # Parse with BeautifulSoup
            soup = BeautifulSoup(html, 'html.parser')
            
            # Remove Wayback toolbar and scripts
            self.remove_wayback_elements(soup)
            
            # Fix asset paths
            self.fix_asset_paths(soup)
            
            # Fix internal links
            self.fix_internal_links(soup)
            
            # Get relative path
            rel_path = os.path.relpath(filepath, self.source_dir)
            output_path = os.path.join(self.output_dir, rel_path)
            
            # Create directory
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            
            # Save cleaned HTML
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(str(soup.prettify()))
            
            self.cleaned += 1
            print(f"✅ Cleaned: {rel_path}")
            return True
            
        except Exception as e:
            print(f"❌ Error cleaning {filepath}: {e}")
            self.failed += 1
            return False
    
    def remove_wayback_elements(self, soup):
        """Remove Wayback Machine toolbar and scripts"""
        # Remove toolbar
        for element in soup.find_all(id=re.compile(r'wm-', re.I)):
            element.decompose()
        
        # Remove archive.org scripts
        for script in soup.find_all('script'):
            if script.get('src') and 'archive.org' in script.get('src', ''):
                script.decompose()
        
        # Remove comments with Wayback info
        for comment in soup.find_all(string=lambda text: isinstance(text, str) and 'archive.org' in text):
            if hasattr(comment, 'extract'):
                comment.extract()
    
    def fix_asset_paths(self, soup):
        """Fix asset paths (images, CSS, JS)"""
        # Fix image sources
        for img in soup.find_all('img'):
            if img.get('src'):
                img['src'] = self.clean_url(img['src'])
        
        # Fix CSS links
        for link in soup.find_all('link', rel='stylesheet'):
            if link.get('href'):
                link['href'] = self.clean_url(link['href'])
        
        # Fix script sources
        for script in soup.find_all('script', src=True):
            if script.get('src'):
                script['src'] = self.clean_url(script['src'])
    
    def fix_internal_links(self, soup):
        """Fix internal page links"""
        for link in soup.find_all('a', href=True):
            link['href'] = self.clean_url(link['href'])
    
    def clean_url(self, url):
        """Clean URL from Wayback format"""
        if not url:
            return url
        
        # Remove Wayback prefix
        # http://web.archive.org/web/20201231120000/http://example.com/page.html
        wayback_pattern = r'https?://web\.archive\.org/web/\d+(?:id_)?/(.*)'
        match = re.match(wayback_pattern, url)
        
        if match:
            url = match.group(1)
        
        # Convert to relative path if same domain
        url = re.sub(r'https?://[^/]+', '', url)
        
        # Remove .html extension for cleaner URLs (optional)
        # url = re.sub(r'\.html$', '', url)
        
        return url if url else '/'
    
    def clean_directory(self):
        """Clean all HTML files in directory"""
        print(f"🧹 Cleaning HTML files from: {self.source_dir}\n")
        print("━" * 50)
        
        html_files = list(Path(self.source_dir).rglob('*.html'))
        total = len(html_files)
        
        print(f"📊 Found {total} HTML files\n")
        
        for i, filepath in enumerate(html_files, 1):
            print(f"[{i}/{total}]", end=" ")
            self.clean_file(str(filepath))
        
        print("\n" + "━" * 50)
        print(f"\n✅ Cleaned: {self.cleaned}")
        print(f"❌ Failed: {self.failed}")
        print(f"📁 Output: {self.output_dir}\n")


def main():
    parser = argparse.ArgumentParser(description='Clean archived HTML files')
    parser.add_argument('--source', default='source/html/', help='Source directory')
    parser.add_argument('--output', default='restored/', help='Output directory')
    
    args = parser.parse_args()
    
    print("\n" + "═" * 50)
    print("  🧹 HTML CLEANER")
    print("  Remove Archive Wrappers")
    print("═" * 50 + "\n")
    
    cleaner = HTMLCleaner(args.source, args.output)
    cleaner.clean_directory()
    
    print("💡 Next steps:")
    print("   1. Review cleaned files in", args.output)
    print("   2. Test locally with: python -m http.server 8000")
    print("   3. Update docs/RECOVERY_LOG.md\n")


if __name__ == '__main__':
    main()
