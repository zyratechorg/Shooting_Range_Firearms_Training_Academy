with open('css/style.css', 'rb') as f:
    content = f.read()

# Try to remove the UTF-16LE appended string and append the correct UTF-8 string
try:
    bad_bytes = "\n.hover-underline:hover { text-decoration: underline !important; }\n".encode('utf-16le')
    if bad_bytes in content:
        content = content.replace(bad_bytes, b'')
    # Also check if just without newline
    bad_bytes2 = ".hover-underline:hover { text-decoration: underline !important; }".encode('utf-16le')
    if bad_bytes2 in content:
        content = content.replace(bad_bytes2, b'')
    
    # Check if there are some random NULL bytes at the end
    while content.endswith(b'\x00') or content.endswith(b'\r') or content.endswith(b'\n'):
        content = content[:-1]
        
    content += b"\n.hover-underline:hover { text-decoration: underline !important; }\n"
    
    with open('css/style.css', 'wb') as f:
        f.write(content)
    print("Fixed CSS file")
except Exception as e:
    print(e)
