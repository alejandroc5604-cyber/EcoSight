# Ecosight

## Project Description

blah blah blah

## Website Setup

The website files are stored in the `webpages/` folder. Each page is kept in its own directory or file, and each section contains different information. For example, `webpages/map/index.html` contains the webpage for viewing the map.

### Planned Structure

```text
webpages/
├── index.html    # Landing page (ecosight.org)
├── about/        # Project information (ecosight.org/about)
├── assets/       # Icons, pictures, and other assets
├── drones/       # Live information about the drones
├── map/          # Map displaying hotspots
├── trash/        # Trash statistics and major hotspots
└── contact/      # Group contact information
```

### Website Icons and Themes

1. Create a logo.
2. Choose a color palette.
3. Create rough hand-drawn sketches of each section.
4. Define the information displayed on each page.

## Python
### Install Python
tutorial: https://realpython.com/installing-python/ 
### Build Python environment
This will let python use both FastAPI and uvicorn modules (run at root of this project!)

tutorial: https://www.w3schools.com/python/python_virtualenv.asp
~~~
python3 -m venv .venv 
.venv/bin/pip install -r api/requirements.txt
.venv/bin/python api/main.py
~~~

