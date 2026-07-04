import os

target = """        <div class="d-flex align-items-center gap-3">
          <a href="#" id="rtl-toggle" class="nav-link fw-bold">RTL</a>
          <a href="#" id="theme-toggle" class="nav-link fs-5"><i class="bi bi-moon-fill"></i></a>
          <a href="login.html" class="nav-link fw-bold position-relative">Login<span class="position-absolute top-25 start-100 translate-middle p-1 bg-danger border border-light rounded-circle"><span class="visually-hidden">New</span></span></a>
          <a href="signup.html" class="btn btn-secondary btn-sm px-3">Join Now</a>
        </div>"""

replacement = """        <div class="d-flex flex-column flex-xl-row align-items-xl-center gap-3 mt-3 mt-xl-0">
          <div class="d-flex align-items-center gap-3 order-2 order-xl-1">
            <a href="#" id="rtl-toggle" class="nav-link fw-bold">RTL</a>
            <a href="#" id="theme-toggle" class="nav-link fs-5"><i class="bi bi-moon-fill"></i></a>
          </div>
          <div class="d-flex align-items-center gap-3 order-1 order-xl-2">
            <a href="login.html" class="nav-link fw-bold position-relative">Login<span class="position-absolute top-25 start-100 translate-middle p-1 bg-danger border border-light rounded-circle"><span class="visually-hidden">New</span></span></a>
            <a href="signup.html" class="btn btn-secondary btn-sm px-3">Join Now</a>
          </div>
        </div>"""

count = 0
for filename in os.listdir('.'):
    if filename.endswith('.html'):
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if target in content:
            new_content = content.replace(target, replacement)
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f'Updated {filename}')
            count += 1

print(f"Updated {count} files.")
