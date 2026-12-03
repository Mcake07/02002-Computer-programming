import os
import urllib.request

base = "https://programmering.compute.dtu.dk/"

# files keeps track of all pages we want to download. Initially, just these 
# three files, but as we download html files, we add other files they reference
files = ["weeks/week01_prep.html", # a page, links to all other pages
         # basic and fontawesome are only referenced in css files
         "_static/basic.css", "_static/vendor/fontawesome/webfonts/fa-solid-900.woff2" ] 

# MathJax, used for rendering math, is the website's only external dependency.
mathjax_web = "https://cdn.jsdelivr.net/npm/mathjax@4/tex-mml-svg.js"

# Keep going until we have downloaded all the files
idx = 0
while idx < len(files):
    file = files[idx]
    idx += 1
    path = os.path.join("programmering_html", file)
    print(f"Downloading {file}")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    urllib.request.urlretrieve(base + file, path)
    if file.endswith(".html"):
        # For html files: find any pages it references 
        # and add them to the list of files to download
        with open(path, encoding="utf-8") as f:
            source = f.read()
        for part in source.split('"../')[1:]: 
            # links look like '../folder/file?v=123'
            # remove everything after the first ", ?, ', or #
            link = part.split('"')[0].split("?")[0].split("'")[0].split("#")[0]
            if '/' in link and link not in files:
                # This is a resouce the website needs, add to the list of files
                files.append(link)
        with open(path, "w", encoding="utf-8") as f:
            f.write(source.replace(mathjax_web, '../_static/mathjax.js')) # use the local MathJax
# Finally, download the local MathJax
urllib.request.urlretrieve(mathjax_web, "programmering_html/_static/mathjax.js")