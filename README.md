# Ubuntu-Requests
Class week 6 assignment on python
This document outlines a Python tool called "Ubuntu Image Fetcher" for downloading images in batches.

The key features of the tool include:
* **Duplicate Prevention:** It checks the hash of each image to avoid downloading the same file twice.
* **Safety Measures:** It validates HTTP headers (`Content-Type`, `Content-Length`) to prevent downloading non-image files or those that are too large.
* **File Naming:** It handles duplicate filenames by automatically adding a number to the end (e.g., `image_1.jpg`).

To use it, you need Python and the `requests` library. You simply run the script and enter the URLs you want to download. The document also provides a list of important security precautions to follow when downloading files from unknown sources.
