import requests
import os
import hashlib
from urllib.parse import urlparse

# Set a maximum file size limit
MAX_SIZE_BYTES = 10 * 1024 * 1024  # 10 MB

def calculate_file_hash(filepath, hash_algorithm='sha256'):
    # (function remains the same as before)
    hasher = hashlib.new(hash_algorithm)
    try:
        with open(filepath, 'rb') as f:
            while chunk := f.read(8192):
                hasher.update(chunk)
    except IOError as e:
        return None
    return hasher.hexdigest()

def fetch_and_save_image(url):
    try:
        # Fetch the image content with a stream to handle large files
        with requests.get(url, stream=True, timeout=10) as response:
            response.raise_for_status()

            # --- Header Checks ---
            content_type = response.headers.get('content-type', '').lower()
            if not content_type.startswith('image/'):
                print(f"✗ The URL content type is not an image ({content_type}). Aborting.")
                return False

            content_length = int(response.headers.get('content-length', 0))
            if content_length > MAX_SIZE_BYTES:
                print(f"✗ File size ({content_length} bytes) exceeds the {MAX_SIZE_BYTES // (1024*1024)}MB limit. Aborting.")
                return False

            # Read the response content into memory and calculate its hash
            image_data = response.content
            new_image_hash = hashlib.sha256(image_data).hexdigest()

        # Check for duplicates using the hash
        IMAGE_DIR = "Fetched_Images"
        if os.path.exists(IMAGE_DIR):
            for filename in os.listdir(IMAGE_DIR):
                filepath = os.path.join(IMAGE_DIR, filename)
                if os.path.isfile(filepath):
                    existing_hash = calculate_file_hash(filepath)
                    if new_image_hash == existing_hash:
                        print(f"✅ Duplicate image found. Already saved as {filename}.")
                        return True

        # Extract filename from Content-Disposition or URL
        filename = "downloaded_image.jpg"
        content_disposition = response.headers.get('content-disposition')
        if content_disposition:
            # Simple check for filename in header
            if "filename=" in content_disposition:
                filename = content_disposition.split('filename=')[1].strip('"')
        else:
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            if not filename or '.' not in filename:
                filename = "downloaded_image.jpg"
        
        filepath = os.path.join(IMAGE_DIR, filename)
        
        # Handle filename collisions for non-identical files
        base, ext = os.path.splitext(filename)
        counter = 1
        original_filepath = filepath
        while os.path.exists(filepath):
            filepath = os.path.join(IMAGE_DIR, f"{base}_{counter}{ext}")
            counter += 1
        if filepath != original_filepath:
            print(f"ⓘ Non-identical file with the same name exists. Saving as {os.path.basename(filepath)}")

        # Save the file
        with open(filepath, 'wb') as f:
            f.write(image_data)
        
        print(f"✓ Successfully fetched and saved: {os.path.basename(filepath)}")
        return True

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An unexpected error occurred for {url}: {e}")
    return False

def main():
    # ... (main function remains the same)
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    print("This tool will now check for duplicate images and validate HTTP headers before saving.")
    
    urls = []
    print("Please enter the image URLs, one per line.")
    print("Enter a blank line (just press Enter) when you're done.")
    
    while True:
        url = input("URL: ").strip()
        if not url:
            break
        urls.append(url)
    
    if not urls:
        print("No URLs entered. Exiting.")
        return
    
    os.makedirs("Fetched_Images", exist_ok=True)
    
    successful_downloads = 0
    total_urls = len(urls)
    
    for i, url in enumerate(urls, 1):
        print(f"\n--- Processing URL {i}/{total_urls}: {url} ---")
        if fetch_and_save_image(url):
            successful_downloads += 1
    
    print("\n--- Download Summary ---")
    print(f"Total URLs processed: {total_urls}")
    print(f"Successful downloads: {successful_downloads}")
    print(f"Failed downloads: {total_urls - successful_downloads}")
    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()