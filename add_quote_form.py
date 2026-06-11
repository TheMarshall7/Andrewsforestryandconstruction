#!/usr/bin/env python3
"""Replace CTA-only quote blocks with name/email/phone form fields."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent

QUOTE_FORM = """<p class="overline" style="margin-bottom:1rem">Get Started</p>
        <h3 class="display display-sm" style="margin-bottom:1rem;color:var(--white);">Request a Quote Today</h3>
        <p style="color:var(--text-secondary);margin-bottom:1.5rem;line-height:1.7;font-size:0.9rem;">Fill in your details and we'll get back to you within one business day.</p>
        <div id="quote-form-wrap">
          <form onsubmit="return handleSubmit(event)" novalidate>
            <div class="form-group">
              <label for="f-name">Name</label>
              <input type="text" id="f-name" name="name" autocomplete="name" required placeholder="Your name">
            </div>
            <div class="form-row">
              <div class="form-group">
                <label for="f-email">Email</label>
                <input type="email" id="f-email" name="email" autocomplete="email" required placeholder="you@email.com">
              </div>
              <div class="form-group">
                <label for="f-phone">Phone</label>
                <input type="tel" id="f-phone" name="phone" autocomplete="tel" required placeholder="613-555-1234">
              </div>
            </div>
            <div class="form-group">
              <label for="f-reason">Quick Reason</label>
              <input type="text" id="f-reason" name="reason" placeholder="e.g. Cedar decking, land clearing, custom slabs...">
            </div>
            <button type="submit" class="btn-primary" style="width:100%;justify-content:center;margin-top:0.5rem;">Submit Quote Request →</button>
            <p class="form-note" style="text-align:center;">Or call <a href="tel:+16134336644" style="color:var(--gold)">613-433-6644</a></p>
          </form>
        </div>
        <div id="form-success" class="form-success" role="status">
          <h4>Thank you!</h4>
          <p>We've received your request and will be in touch within one business day.</p>
        </div>"""

CTA_PATTERN = re.compile(
    r'<p class="overline" style="margin-bottom:1rem">Get Started</p>\s*'
    r'<h3 class="display display-sm" style="margin-bottom:1\.5rem;color:var\(--white\);">Request a Quote Today</h3>\s*'
    r'<p style="color:var\(--text-secondary\);margin-bottom:2rem;line-height:1\.7;">[^<]*</p>\s*'
    r'<div style="display:flex;flex-direction:column;gap:1rem;align-items:center;">.*?</div>',
    re.DOTALL,
)

HANDLE_SUBMIT = """
function handleSubmit(e){
  if(e) e.preventDefault();
  var name = document.getElementById('f-name').value.trim();
  var email = document.getElementById('f-email').value.trim();
  var phone = document.getElementById('f-phone').value.trim();
  if(!name || !email || !phone){
    alert('Please fill in your name, email, and phone number to continue.');
    return false;
  }
  document.getElementById('quote-form-wrap').style.display='none';
  document.getElementById('form-success').style.display='block';
  document.getElementById('form-success').scrollIntoView({behavior:'smooth',block:'center'});
  return false;
}"""

OLD_HANDLE_SUBMIT = re.compile(
    r"function handleSubmit\(\)\{[^}]+\}[^}]+\}[^}]+\}[^}]+\}",
    re.DOTALL,
)


def patch_file(path: Path) -> bool:
    text = path.read_text(encoding="utf-8")
    original = text

    text = text.replace("border-radius:12px;text-align:center;", "border-radius:12px;text-align:left;")
    text, n = CTA_PATTERN.subn(QUOTE_FORM, text)
    if n == 0:
        return False

    if "function handleSubmit" not in text:
        text = text.replace("</script>\n</body>", HANDLE_SUBMIT + "\n</script>\n</body>")
    else:
        text = OLD_HANDLE_SUBMIT.sub(HANDLE_SUBMIT.strip(), text)

    if text != original:
        path.write_text(text, encoding="utf-8")
        return True
    return False


def main():
    updated = []
    for path in sorted(ROOT.rglob("*.html")):
        if "RESTORTATION" in str(path):
            continue
        if patch_file(path):
            updated.append(path.relative_to(ROOT))
    print(f"Updated {len(updated)} files:")
    for p in updated:
        print(f"  {p}")


if __name__ == "__main__":
    main()
