# Mail playbook

How to make a house mail that Anuraj (Web Admin) pastes into Gmail and sends to the group.
Based on the debate mails of 24 December 2026. Past failures and the pre-send phone test are in `lessons.md`.

**Reference mails:**

- `events/debate-competition.html` · registration mail
- `events/debate-competition-live-now.html` · live mail
- `team-onboarding/pr-core-team.html` and `team-onboarding/pr-cohead.html` · personal welcome mails, light theme, signed by the Web Admin. Fill the name when copying: `python3 scripts/copy-mail.py team-onboarding/pr-core-team.html NAME="..."`. The button opens a personal welcome gift in the Lounge, so add the person to `welcome_gifts` (SundarbansWeb) first. Student emails and group links stay out of this public repo
- `events/free-fire-game-night.html` · the compact footer that every new mail uses

Start an event mail from the matching one. It already works with `<style>` removed, which the `design-library/` files do not.

## What Anuraj sends, and what to ask for

He gives the poster and the PR text. The PR text is the only source of facts. Check it for the date, start time, deadline, registration link, and where the event happens. Name anything missing in your reply and leave it out of the mail.

## Steps

1. **Theme.** Take the setting and colours from the poster. The debate poster was a stage, so the mail became a theatre: curtain on top, seats at the bottom. Done when every added image belongs to that one setting.
2. **Copy, by Gemini Helium.** Send it the facts, the send time and the rules under "Copy". Done when every statement traces back to the PR text.
3. **Images, by GPT 6 Luna** (`imagegen` skill). Two or three pieces: a top band, a small emblem, a bottom band. Give it the poster to match, and ask for a flat green background, then transparency. Remove leftover haze and green edges, resize to twice the display size, and view each one on dark and on white.
4. **Build** in the layout below.
5. **Check** at 390px wide with `<style>` removed. Show Anuraj a screenshot.
6. **Publish the images.** Commit them, push the branch to the `myfork` remote, and use `https://cdn.jsdelivr.net/gh/Anuraj-dev/sundarbans_email_template@<commit>/assets/<file>`. A push needs his go-ahead, so ask when you show the screenshot. The fork must stay public, because sent mails keep loading from it.
7. **Copy** with `python3 scripts/copy-mail.py <file>`. It takes the place of whatever is on his clipboard, so run it when he asks for the mail.
8. **Test** with the steps in `lessons.md` before the group send.

## Layout

One column, 560px wide at most, tables with inline styles, in this order:

1. Top image band, edge to edge
2. Round logo (`assets/sundarbans-logo-round.png`, 64px), "Sundarbans House", "IIT Madras BS Degree". The black circle is part of the image, so dark mode cannot recolour it
3. **Poster, edge to edge.** Anuraj wants the poster first, in live mails too
4. Small emblem and a serif headline (34px)
5. "Dear Students," and one or two short paragraphs (16.5px)
6. Registration mail only: two rows, "Register by" and "Debate begins"
7. One full-width button. Registration mail only: one line under it about signing in. In a live mail that opens Meet, the button stands alone
8. Closing line
9. **Compact footer**, then the bottom image band

Say each fact once near the button. Anuraj removed the "Status" and "Started" rows from the live mail because they repeated the text, and the written-out Meet link because the button already opens it.

**Compact footer.** Anuraj asked for this on all future mails, because the stacked, centred footer in the debate mails was too big. Copy the `FOOTER` block from `events/free-fire-game-night.html` and change only the colours:

- A thin line on top, then one row with two columns, side by side on phones too
- Left: "Warm regards,", name (17px serif bold), role in small accent capitals, "IIT Madras BS Degree", motto in small accent capitals
- Right: four 18px social icons in one row, with "© 2026 Sundarbans House" under them
- Signer: whoever sends the mail. For Anuraj that is Web Admin · Sundarbans House

**Debate colours:** page `#0B0605`, mail `#170B09`, headings `#FBEFDC`, body `#EBDCC8`, small text `#CDB59C`, gold `#EDBE72`, button `#8F1D1B` with `#FFF3DF` text and a `#D9A45B` border. Every text pair is above 8:1.

## Copy

- Simple, formal and accurate. Keep jokes and hype from the PR text out.
- **Subject:** one continuous phrase, with no dots, dashes or other separators. Put the event or the deadline in the first 40 characters.
  - Registration: `Register by 5 PM for the Debate Competition at 7 PM today`
  - Live: `The Debate Competition is now live`
- **Headline:** the one thing to know now, such as "Registration closes at 5:00 PM".

## Links

- **Register:** the event's share link, `https://sundarbans.iitmbs.org/#/lounge?view=events&register=<event id>`. It opens the form after sign-in.
- **Join live:** `https://sundarbans.iitmbs.org/#/lounge?room=live`. It opens the Live tab, which shows "Join on Meet" from 15 minutes before the start, and only if the event has a Meet link in admin. With a Meet link from Anuraj, the button can open Meet directly.

## Not confirmed yet

As of 24 December 2026, neither debate mail has a recorded check in the Gmail phone app. When Anuraj reports how they looked, replace this section with the result.
