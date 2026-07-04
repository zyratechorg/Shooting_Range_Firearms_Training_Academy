import glob

html_files = glob.glob('*.html')
old_link = '<a href="login.html" class="nav-link fw-bold">Login</a>'
new_link = '<a href="login.html" class="nav-link fw-bold position-relative">Login<span class="position-absolute top-25 start-100 translate-middle p-1 bg-danger border border-light rounded-circle"><span class="visually-hidden">New</span></span></a>'

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if old_link in content:
        content = content.replace(old_link, new_link)
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {file}")
