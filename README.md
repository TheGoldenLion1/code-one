# Department of Anomalous Affairs

A website for a fictional covert agency set in the Marvel Cinematic Universe.
This is fan fiction. It is not a real government agency and is not affiliated
with the U.S. government, Marvel or Disney.

Live site: https://thegoldenlion1.github.io/department-of-anomalous-affairs/

Story plans and house rules are in `STORY.md` (spoilers).

## Making changes

The pages are generated, so edit the text in `tools/`, not in the `.html` files.
Then run `python3 tools/build.py` and commit everything. The live site updates
from the `main` branch. No installs are needed.

- `tools/build.py`: about, records, search and 404 pages, plus the shared header and footer
  (the top menu is the `NAV` list and the links at the bottom are the `FOOTER` list; add new pages to both)
- `tools/hometext.py`: the home page
- `tools/cases.py`: the case files
- `tools/casetext.py`: the longer case file sections, such as background, statements and readings
- `tools/casedocs.py`: the one-off documents in a few case files, such as a timetable or a letter
- `tools/abouttext.py`: the text of the About page
- `tools/offices.py`: the office pages
- `tools/officetext.py`: the longer office descriptions, duties and teams. Team sizes must add up
- `tools/staff.py`: the staff page. Add a person to the list
- `tools/notices.py`: public notices. Add new ones at the top of the list. The newest five are
  shown in full and the rest fold down to a title
- `tools/annual.py`: the 2026 annual report. Public totals must add up and cleared totals must not;
  the build stops if either is wrong
- `tools/annualtext.py`: the longer text of the annual report, and the short title for each month
- `tools/handbook.py`: the rules in the employee handbook
- `tools/handbooktext.py`: the guidance under each rule, and the opening and closing sections
- `tools/interagency.py`: letters to and from the other Marvel agencies
- `tools/hiddenfile.py`: the hidden file on Edith and the clues that lead to it (spoilers)
- `tools/policytext.py`: the privacy, accessibility and records requests pages. The privacy and
  accessibility statements describe the real site, so keep them true
- `tools/policies.py`: the layout of those pages and the "last reviewed" lines
- `tools/reporttext.py`: the report page. The answers the form gives are in `script.js`
- `tools/mappage.py`: the map page. The text and visitor details for each map location are in `script.js`
- `tools/mkindex.py`: rebuilds the search index (`build.py` runs it)
- `tools/onefile.py`: optional, bundles the site into a single file (needs Pillow)
- `tools/check.js`: checks every page for errors, broken links and layout problems (needs Playwright)
- `style.css` and `script.js`: edit these directly, then run `build.py` so browsers load the new version

Every page has two versions of its text: the public story (`class="pub"`) and
the truth (`class="int"`). In the tools, `v("public", "cleared")` writes both.

Keep the layout plain: lists with thin lines, and no more than one shaded fact box in the side column. Rows of
cards or boxes make the site look less official.

Office pages give each kind of section its own form: numbered steps for a procedure, a table for teams and a short
timeline for history. The On this page menu is made from the headings.

Long sections fold: handbook guidance, the months of the annual report and older notices. Never fold the links at the
bottom of the page, on any screen: showing them all looks more official. Write times as 6:40 a.m., not 06:40.

Pages print as plain black text on white, with folded sections opened. The print styles are at the end of `style.css`.
Use American wording: staff member, fall, rowboat, dock.

Keep the fictional website banner and the fan fiction notice on every page.
If the repository is renamed, update the address in `tools/build.py`.

State outlines come from U.S. Census data via us-atlas (ISC license). Public Sans,
Merriweather and Courier Prime are open licensed; see `assets/fonts/`.
