import glob
import re

html_files = glob.glob('*.html')

pattern = r'<li class="nav-item">\s*<a class="nav-link(?: active)?" href="index\.html">Home</a>\s*</li>\s*<li class="nav-item">\s*<a class="nav-link(?: active)?" href="home-2\.html">Home 2</a>\s*</li>'

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    is_index_active = 'class="nav-link active" href="index.html"' in content
    is_home2_active = 'class="nav-link active" href="home-2.html"' in content
    
    dropdown_active = ' active' if (is_index_active or is_home2_active) else ''
    
    dropdown_html = f"""<li class="nav-item dropdown">
            <a class="nav-link dropdown-toggle{dropdown_active}" href="#" id="homeDropdown" role="button" data-bs-toggle="dropdown" aria-expanded="false">
              Home
            </a>
            <ul class="dropdown-menu dropdown-menu-dark border-secondary" aria-labelledby="homeDropdown">
              <li><a class="dropdown-item{' active' if is_index_active else ''}" href="index.html">Home 1</a></li>
              <li><a class="dropdown-item{' active' if is_home2_active else ''}" href="home-2.html">Home 2</a></li>
            </ul>
          </li>"""
          
    new_content = re.sub(pattern, dropdown_html, content)
    
    if new_content != content:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {file}")
    else:
        print(f"No match found in {file}")
