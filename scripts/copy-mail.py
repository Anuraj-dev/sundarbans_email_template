#!/usr/bin/env python3
"""Copy a mail template to the clipboard, ready to paste into Gmail.

    python3 scripts/copy-mail.py events/some-mail.html           # check, then copy
    python3 scripts/copy-mail.py events/some-mail.html --check   # check only
    python3 scripts/copy-mail.py team-onboarding/pr-core-team.html NAME="Asha Rao" WHATSAPP_LINK=https://...

KEY=value fills {{KEY}} in the mail. A mail with an unfilled {{KEY}} is not copied.

Keeps only the outer table: a pasted <title> or preheader shows up as text in the mail.
Refuses images Gmail would lose (local paths) or attach (data: URIs), and dead image links.
"""
import html as entities
import re
import subprocess
import sys
import urllib.request

args = [a for a in sys.argv[1:] if a != "--check"]
fields = dict(a.split("=", 1) for a in args[1:] if "=" in a)
if not args or len(fields) != len(args) - 1:
    sys.exit(__doc__)

html = open(args[0], encoding="utf-8").read()
for key, value in fields.items():
    if "{{" + key + "}}" not in html:
        sys.exit(f"Not copied: the mail has no {{{{{key}}}}}")
    html = html.replace("{{" + key + "}}", entities.escape(value))
html = html[html.index("<table"):html.rindex("</table>") + len("</table>")]
html = re.sub(r"<!--.*?-->", "", html, flags=re.S)

images = sorted(set(re.findall(r'<img[^>]*?\ssrc="([^"]+)"', html)))
problems = [f"not filled in: {field}" for field in sorted(set(re.findall(r"{{\w+}}", html)))]
for src in images:
    if not src.startswith("https://"):
        problems.append(f"not a public link: {src[:80]}")
        continue
    try:
        request = urllib.request.Request(src, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request, timeout=20) as reply:
            if not reply.headers.get_content_type().startswith("image/"):
                problems.append(f"not an image: {src}")
    except OSError as error:
        problems.append(f"{error}: {src}")
if problems:
    sys.exit("Not copied:\n  " + "\n  ".join(problems))
print(f"{len(images)} image links work, {len(html)} characters")

if "--check" not in sys.argv:
    subprocess.run(["wl-copy", "--type", "text/html"], input=html.encode(), check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    pasted = subprocess.run(["wl-paste", "--no-newline", "--type", "text/html"],
                            capture_output=True, check=True).stdout
    if pasted != html.encode():
        sys.exit("The clipboard does not match the mail")
    print("Copied to the clipboard")
