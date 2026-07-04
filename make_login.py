import re

with open('signup.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace title
content = content.replace('<title>Elite Academy | Sign Up</title>', '<title>Elite Academy | Login</title>')

# Replace Header
content = re.sub(r'(<!-- Page Header -->\s*<section[^>]*>\s*<div[^>]*>\s*)<h1[^>]*>.*?</h1>\s*<p[^>]*>.*?</p>',
                 r'\1<h1 class="display-4 fw-bold">WELCOME <span style="color: var(--secondary-color);">BACK</span></h1>\n      <p class="lead text-muted mx-auto" style="max-width: 600px;">Access your elite training dashboard.</p>',
                 content, flags=re.DOTALL)

# Replace the Form Section
form_section = """<!-- Login Form Section -->
  <section class="py-5 bg-surface">
    <div class="container py-5">
      <div class="row justify-content-center">
        <div class="col-lg-6" data-aos="fade-up">
          <div class="card bg-color border-0 shadow-lg p-4 p-md-5 rounded-4 position-relative overflow-hidden">
            <!-- Background Accents -->
            <div class="position-absolute top-0 end-0 p-5 opacity-25" style="transform: translate(30%, -30%);">
              <i class="bi bi-shield-lock text-secondary" style="font-size: 15rem;"></i>
            </div>
            
            <div class="position-relative z-index-1">
              <div class="text-center mb-5">
                <h3 class="fw-bold">Login to Your Account</h3>
                <p class="text-muted">Enter your credentials below to continue.</p>
              </div>
              
              <form>
                <div class="mb-4">
                  <label class="form-label text-muted small">Email Address</label>
                  <input type="email" class="form-control bg-surface border-secondary text-body" required>
                </div>
                <div class="mb-4">
                  <div class="d-flex justify-content-between">
                    <label class="form-label text-muted small">Password</label>
                    <a href="#" class="text-secondary small text-decoration-none">Forgot password?</a>
                  </div>
                  <input type="password" class="form-control bg-surface border-secondary text-body" required>
                </div>
                
                <div class="form-check mb-4">
                  <input class="form-check-input bg-surface border-secondary" type="checkbox" id="rememberMe">
                  <label class="form-check-label text-muted small" for="rememberMe">
                    Remember me
                  </label>
                </div>
                
                <div class="d-grid mt-5">
                  <button type="submit" class="btn btn-secondary btn-lg py-3 fw-bold text-uppercase position-relative">
                    Secure Login 
                    <span class="position-absolute top-0 start-100 translate-middle badge rounded-pill bg-danger border border-light">
                      <i class="bi bi-shield-check"></i>
                      <span class="visually-hidden">Secure</span>
                    </span>
                  </button>
                </div>
                
                <div class="text-center mt-4 text-muted small">
                  Don't have an account? <a href="signup.html" class="text-secondary fw-bold text-decoration-none">Join Now</a>
                </div>
              </form>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>"""

content = re.sub(r'<!-- Registration Form Section -->.*?<!-- Footer -->', form_section + '\n\n  <!-- Footer -->', content, flags=re.DOTALL)

with open('login.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Created login.html")
