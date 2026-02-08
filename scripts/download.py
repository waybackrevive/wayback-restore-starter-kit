#!/usr/bin/env python3
"""
Download HTML pages from Wayback Machine
Usage: python download.py --domain example.com --urls urls.txt --output source/html/
"""

import argparse
import os
import requests
import time
from urllib.parse import urlparse
import csv


class WaybackDownloader:
    """Download pages from Wayback Machine"""
    
    ARCHIVE_URL = "http://web.archive.org/web"
    
    def __init__(self, domain, output_dir):
        self.domain = domain
        self.output_dir = output_dir
        self.downloaded = 0
        self.failed = 0
        
        os.makedirs(output_dir, exist_ok=True)
    
    def download_url(self, url, timestamp=None):
        """Download a single URL"""
        try:
            # Get best snapshot if timestamp not provided
            if not timestamp:
                timestamp = self.get_latest_snapshot(url)
                if not timestamp:
                    print(f"❌ No snapshot found: {url}")
                    self.failed += 1
                    return False
            
            # Construct archive URL
            archive_url = f"{self.ARCHIVE_URL}/{timestamp}id_/{url}"
            
            print(f"⏬ Downloading: {url}")
            response = requests.get(archive_url, timeout=30)
            response.raise_for_status()
            
            # Save file
            filename = self.url_to_filename(url)
            filepath = os.path.join(self.output_dir, filename)
            
            # Create subdirectories if needed
            os.makedirs(os.path.dirname(filepath), exist_ok=True)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(response.text)
            
            self.downloaded += 1
            print(f"✅ Saved: {filename}")
            
            # Be respectful - rate limit
            time.sleep(1)
            return True
            
        except Exception as e:
            print(f"❌ Error downloading {url}: {e}")
            self.failed += 1
            return False
    
    def get_latest_snapshot(self, url):
        """Get latest snapshot timestamp for URL"""
        try:
            api_url = f"http://archive.org/wayback/available?url={url}"
            response = requests.get(api_url, timeout=10)
            data = response.json()
            
            if data.get('archived_snapshots', {}).get('closest'):
                return data['archived_snapshots']['closest']['timestamp']
            return None
        except:
            return None
    
    def url_to_filename(self, url):
        """Convert URL to safe filename"""
        parsed = urlparse(url)
        path = parsed.path.strip('/')
        
        if not path or path == '':
            return 'index.html'
        
        # Add .html if no extension
        if not os.path.splitext(path)[1]:
            path += '.html'
        
        return path
    
    def download_from_file(self, urls_file):
        """Download URLs from a file"""
        print(f"\n📥 Loading URLs from: {urls_file}\n")
        
        urls = []
        
        # Try CSV first
        try:
            with open(urls_file, 'r', encoding='utf-8') as f:
                reader = csv.reader(f)
                next(reader, None)  # Skip header
                urls = [row[0] for row in reader if row]
        except:
            # Try plain text
            with open(urls_file, 'r', encoding='utf-8') as f:
                urls = [line.strip() for line in f if line.strip()]
        
        print(f"📊 Found {len(urls)} URLs to download\n")
        print("━" * 50)
        
        for i, url in enumerate(urls, 1):
            print(f"\n[{i}/{len(urls)}]")
            self.download_url(url)
        
        print("\n" + "━" * 50)
        print(f"\n✅ Downloaded: {self.downloaded}")
        print(f"❌ Failed: {self.failed}")
        print(f"📁 Output directory: {self.output_dir}\n")


def main():
    parser = argparse.ArgumentParser(description='Download pages from Wayback Machine')
    parser.add_argument('--domain', required=True, help='Domain name')
    parser.add_argument('--urls', required=True, help='File with URLs (CSV or TXT)')
    parser.add_argument('--output', default='source/html/', help='Output directory')
    
    args = parser.parse_args()
    
    print("\n" + "═" * 50)
    print("  📥 WAYBACK DOWNLOADER")
    print("  Download Pages from Archive")
    print("═" * 50 + "\n")
    
    downloader = WaybackDownloader(args.domain, args.output)
    downloader.download_from_file(args.urls)
    
    print("💡 Next steps:")
    print("   1. Review downloaded files in", args.output)
    print("   2. Run cleaning script to remove archive wrappers")
    print("   3. Check docs/RECOVERY_LOG.md\n")


if __name__ == '__main__':
    main()
