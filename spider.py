import os
import argparse
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from pathlib import Path

visited_urls = set()

def download_image(img_url, output_dir):
    try:
        response = requests.get(img_url, timeout=10)
        response.raise_for_status()
        img_name = os.path.basename(urlparse(img_url).path)
        if not img_name:
            img_name = "image.jpg"

        save_path = os.path.join(output_dir, img_name)
        with open(save_path, 'wb') as f:
            f.write(response.content)
        print(f"✅ Saved: {save_path}")
    except Exception as e:
        print(f"❌ Failed to download {img_url}: {e}")

def scrape_images(url, output_dir, depth, max_depth):
    if url in visited_urls or depth > max_depth:
        return ##base of the reccursion
    visited_urls.add(url)## adding to the set

    try:
        response = requests.get(url, timeout=10) 
	# 		What requests.get() does:
	# Sends an HTTP GET request to the URL you provide.
	# Returns a Response object that includes:
	# .status_code – the HTTP status (e.g., 200, 404)
	# .text – the response body as a string (HTML, etc.)
	# .content – raw bytes (useful for images/files)
	# .json() – parses JSON if response is JSON
        response.raise_for_status()
	# 	Checks the HTTP response status code.
	# If the request was successful (status code 200–299), it does nothing.
	# If the response was an error (like 404 Not Found, 403 Forbidden, 500 Server Error), it raises an exception:
    except Exception as e:
        print(f"❌ Failed to fetch {url}: {e}")
        return

    soup = BeautifulSoup(response.text, 'html.parser')
	#eza badna l test parsed mn l html
	# 	url = "https://www.aub.edu.lb/"
	# response = requests.get(url)
	# soup = BeautifulSoup(response.text, 'html.parser')
	# # Get all the visible text from the page
	# text = soup.get_text()
	# print(text)

    for img in soup.find_all('img'):
        src = img.get('src')
        if src:
            img_url = urljoin(url, src)
            download_image(img_url, output_dir)

    # Recurse into internal links
    if depth < max_depth:
        for link in soup.find_all('a'):
            href = link.get('href')
            if href:
                full_url = urljoin(url, href)
                if urlparse(full_url).netloc == urlparse(url).netloc:
                    scrape_images(full_url, output_dir, depth + 1, max_depth)

def main():
    parser = argparse.ArgumentParser(description="Image scraper (with recursion and output path support)") ## bas thot program.ph -h byaatina l program arguments
	##The -h / --help option is added automaticall	y by argparse — you don’t need to define it
	##if i want to disable the -h (add_help=False)
    parser.add_argument("url", help="URL to scrape")
	##if i want to force an arg (required=True)
    parser.add_argument("-r", action="store_true", help="Enable recursive scraping")
    parser.add_argument("-l", type=int, default=5, help="Maximum recursion depth (default: 5)")
    parser.add_argument("-p", type=str, default="./data", help="Output path for downloaded images (default: ./data)")
    args = parser.parse_args()

    # Create output directory if it doesn't exist
    output_dir = Path(args.p)
    output_dir.mkdir(parents=True, exist_ok=True)
	##parents=True
	# If True, it creates any missing parent directories as needed.
	# For example:
	# Path("a/b/c").mkdir(parents=True)
	# will create a/, then a/b/, and finally a/b/c/, even if none of them existed before.

	# exist_ok=True
	# If True, it will not raise an error if the directory already exists.
	# So your script won’t crash if you run it twice and the folder is already there.
    if args.r:
        scrape_images(args.url, str(output_dir), depth=0, max_depth=args.l)
    else:
        scrape_images(args.url, str(output_dir), depth=0, max_depth=0)

if __name__ == "__main__":
    main()


