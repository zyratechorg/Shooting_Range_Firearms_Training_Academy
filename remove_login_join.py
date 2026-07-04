import os

target = """          <div class="d-flex align-items-center gap-3 order-1 order-xl-2">
            <a href="login.html" class="nav-link fw-bold position-relative">Login<span class="position-absolute top-25 start-100 translate-middle p-1 bg-danger border border-light rounded-circle"><span class="visually-hidden">New</span></span></a>
            <a href="signup.html" class="btn btn-secondary btn-sm px-3">Join Now</a>
          </div>"""

for f in os.listdir('.'):
    if f.endswith('.html'):
        with open(f, 'r', encoding='utf-8') as file:
            content = file.read()
        
        if target in content:
            new_content = content.replace(target + '\n', '')
            if new_content == content:
                new_content = content.replace(target, '')
            with open(f, 'w', encoding='utf-8') as file:
                file.write(new_content)
            print(f"Updated {f}")
