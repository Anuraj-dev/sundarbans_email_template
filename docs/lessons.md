# Lessons

Mistakes that reached real inboxes, and the rule each one gave us. Newest first.

## 2026-12-22 · Core team recruitment mail looked broken on phones

**Mail:** `invitations/core-team-community-recruitment-2026.html`

**The mistake:** the mail was pasted into Gmail and sent to the house group without a test on a real phone. It could not be fixed after sending.

| What we saw in Gmail on Android, dark mode | Cause | Rule |
|---|---|---|
| Columns squeezed side by side, button text on two lines | Pasting into Gmail removed `<style>`, so the `@media` rules never ran | Build a single-column layout with inline styles that works with `<style>` deleted. Add `white-space:nowrap` to short button labels |
| Cream boxes behind the illustrations | Dark mode darkened the page, but the PNGs had a solid cream background | Export illustrations as transparent PNGs and check them on light and dark backgrounds |
| White text on yellow buttons | Dark mode changed the dark text to white | Use a dark button with bright text, such as `#2A1A0F` with `#F2A93B` |

**Caught before sending:**

- Images used local paths (`../assets/...`) and did not load in Gmail. Use public HTTPS links, pinned to a commit when they come from jsDelivr.
- Never embed images in the pasted HTML as `data:` URIs. Gmail turns them into attachments (seen in the test of the debate mail, 2026-12-24).
- The `<title>` text appeared at the top of the pasted mail. Leave `<head>` and the hidden preheader out of the copy you paste.

**Also missed:** the subject and heading said "Cultural" but the button said "Culturals". Compare names across the subject, headings and buttons.

**Status:** the template was changed to follow these rules in commit `60e7af7`. There is no record of that version being tested on a phone, so test it before reusing it.

### Before sending to a group

1. Delete `<style>` from a copy and check it at 375px. It must still read well.
2. Paste the mail into Gmail exactly as you will for the real send, and send it to yourself only.
3. Open it in the Gmail app on a phone, in light mode and dark mode. Check images, columns, buttons and links.
4. Fix any problem and send yourself a new test. Send to the group only after a clean test.
