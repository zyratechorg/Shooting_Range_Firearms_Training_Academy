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
                <a href="index.html" class="d-inline-flex align-items-center gap-2 text-decoration-none text-white mb-4">
                  <svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="var(--secondary-color)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>
                    <circle cx="12" cy="12" r="3"></circle>
                    <line x1="12" y1="9" x2="12" y2="15"></line>
                    <line x1="9" y1="12" x2="15" y2="12"></line>
                  </svg>
                  <span class="fs-4 fw-bold font-outfit" style="letter-spacing: 1px;">ELITE<span style="color:var(--secondary-color)">ACADEMY</span></span>
                </a>
                <h3 class="fw-bold">Login to Your Account</h3>
                <p class="text-muted">Enter your credentials below to continue.</p>
              </div>
              
              <form>
                <div class="mb-4">
                  <label class="form-label text-muted small">Email Address</label>
                  <input type="email" class="form-control bg-surface border-secondary text-body" required>
                </div>
                <div class="mb-4">
                  <div class="d-flex justify-content-between align-items-center mb-2">
                    <label class="form-label text-muted small mb-0">Password</label>
                    <a href="#" class="text-secondary small text-decoration-none">Forgot password?</a>
                  </div>
                  <div class="input-group">
                    <input type="password" id="loginPassword" class="form-control bg-surface border-secondary text-body border-end-0" required>
                    <button class="btn border border-secondary border-start-0 bg-surface text-muted" type="button" id="togglePassword" title="Toggle password visibility">
                      <i class="bi bi-eye" id="togglePasswordIcon"></i>
                    </button>
                  </div>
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
                
                <div class="text-center mt-4 pt-2">
                  <p class="text-muted small mb-3">Or continue with</p>
                  <div class="d-flex justify-content-center gap-3">
                    <a href="#" class="btn btn-outline-secondary rounded-circle d-flex align-items-center justify-content-center" style="width: 45px; height: 45px;" title="Login with Apple">
                      <i class="bi bi-apple fs-5"></i>
                    </a>
                    <a href="#" class="btn btn-outline-secondary rounded-circle d-flex align-items-center justify-content-center" style="width: 45px; height: 45px;" title="Login with Google">
                      <i class="bi bi-google fs-5"></i>
                    </a>
                    <a href="#" class="btn btn-outline-secondary rounded-circle d-flex align-items-center justify-content-center" style="width: 45px; height: 45px;" title="Login with Facebook">
                      <i class="bi bi-facebook fs-5"></i>
                    </a>
                  </div>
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

content = re.sub(r'<!-- Registration Form Section -->.*?</section>', form_section, content, flags=re.DOTALL)

with open('login.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Created login.html")
