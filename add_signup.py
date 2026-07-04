import os

target = """          <div class="d-flex align-items-center gap-3 order-2 order-xl-1">
            <a href="#" id="rtl-toggle" class="nav-link fw-bold">RTL</a>
            <a href="#" id="theme-toggle" class="nav-link fs-5"><i class="bi bi-moon-fill"></i></a>
          </div>"""

replacement = """          <div class="d-flex align-items-center gap-3 order-2 order-xl-1">
            <a href="#" id="rtl-toggle" class="nav-link fw-bold">RTL</a>
            <a href="#" id="theme-toggle" class="nav-link fs-5"><i class="bi bi-moon-fill"></i></a>
          </div>
          <div class="d-flex align-items-center gap-3 order-1 order-xl-2">
            <a href="signup.html" class="btn btn-secondary btn-sm px-3">Sign Up</a>
          </div>"""

for f in os.listdir('.'):
    if f.endswith('.html'):
        with open(f, 'r', encoding='utf-8') as file:
            content = file.read()
        
        if target in content:
            new_content = content.replace(target, replacement)
            with open(f, 'w', encoding='utf-8') as file:
                file.write(new_content)
            print(f"Updated {f}")
