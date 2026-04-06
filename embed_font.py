
import base64
import os

font_path = "Array-Regular.otf"
html_path = "ui.html"

# Read font file
with open(font_path, "rb") as font_file:
    font_data = font_file.read()
    base64_font = base64.b64encode(font_data).decode("utf-8")

# Create @font-face rule
font_face_css = f"""
        @font-face {{
            font-family: 'Array';
            src: url(data:font/otf;base64,{base64_font}) format('opentype');
            font-weight: normal;
            font-style: normal;
        }}
"""

# Read HTML file
with open(html_path, "r", encoding="utf-8") as html_file:
    html_content = html_file.read()

# Insert @font-face at the beginning of the <style> block
if "<style>" in html_content:
    parts = html_content.split("<style>", 1)
    new_html_content = parts[0] + "<style>" + font_face_css + parts[1]
    
    # Replace Orbitron with Array in specific usage
    # The user wants "Array Regular" which I've named 'Array'
    # Currently .app-title uses 'Orbitron'
    new_html_content = new_html_content.replace("'Orbitron', 'Courier New', monospace", "'Array', sans-serif")
    
    # Write back to file
    with open(html_path, "w", encoding="utf-8") as html_file:
        html_file.write(new_html_content)
    print("Successfully embedded font and updated CSS.")
else:
    print("Could not find <style> tag in ui.html")
