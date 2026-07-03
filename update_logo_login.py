import os
import glob

old_logo = """<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="var(--secondary-color)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <circle cx="12" cy="12" r="10"></circle>
          <circle cx="12" cy="12" r="6"></circle>
          <circle cx="12" cy="12" r="2"></circle>
          <line x1="12" y1="2" x2="12" y2="4"></line>
          <line x1="12" y1="20" x2="12" y2="22"></line>
          <line x1="2" y1="12" x2="4" y2="12"></line>
          <line x1="20" y1="12" x2="22" y2="12"></line>
        </svg>"""

old_logo_footer = """<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="var(--secondary-color)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <circle cx="12" cy="12" r="10"></circle>
              <circle cx="12" cy="12" r="6"></circle>
              <circle cx="12" cy="12" r="2"></circle>
              <line x1="12" y1="2" x2="12" y2="4"></line>
              <line x1="12" y1="20" x2="12" y2="22"></line>
              <line x1="2" y1="12" x2="4" y2="12"></line>
              <line x1="20" y1="12" x2="22" y2="12"></line>
            </svg>"""

new_logo = """<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="var(--secondary-color)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>
          <circle cx="12" cy="12" r="3"></circle>
          <line x1="12" y1="9" x2="12" y2="15"></line>
          <line x1="9" y1="12" x2="15" y2="12"></line>
        </svg>"""

new_logo_footer = """<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="var(--secondary-color)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>
              <circle cx="12" cy="12" r="3"></circle>
              <line x1="12" y1="9" x2="12" y2="15"></line>
              <line x1="9" y1="12" x2="15" y2="12"></line>
            </svg>"""

old_nav_right = """<div class="d-flex align-items-center gap-3">
          <a href="#" id="rtl-toggle" class="nav-link fw-bold">RTL</a>
          <a href="#" id="theme-toggle" class="nav-link fs-5"><i class="bi bi-moon-fill"></i></a>
          <a href="signup.html" class="btn btn-secondary btn-sm px-3">Join Now</a>
        </div>"""

new_nav_right = """<div class="d-flex align-items-center gap-3">
          <a href="#" id="rtl-toggle" class="nav-link fw-bold">RTL</a>
          <a href="#" id="theme-toggle" class="nav-link fs-5"><i class="bi bi-moon-fill"></i></a>
          <a href="login.html" class="nav-link fw-bold">Login</a>
          <a href="signup.html" class="btn btn-secondary btn-sm px-3">Join Now</a>
        </div>"""

html_files = glob.glob('*.html')
for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace logo in nav
    content = content.replace(old_logo, new_logo)
    
    # Replace logo in footer
    content = content.replace(old_logo_footer, new_logo_footer)

    # Replace nav right section
    content = content.replace(old_nav_right, new_nav_right)

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print(f"Updated {len(html_files)} html files.")
