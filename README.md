# Department of Anomalous Affairs

A website for a fictional covert agency set in the Marvel Cinematic Universe.
This is fan fiction. It is not a real government agency and is not affiliated
with the U.S. government, Marvel or Disney.

Open `index.html` in a browser. There is nothing to install or build.

Every page has two versions of its text: the public story (`class="pub"`) and
the truth (`class="int"`). The **See the cleared view** button switches between them.

- `index.html`, `about.html`, `records.html`, `map.html`, `report.html`: the pages
- `case-*.html`: one full case file per record
- `office-*.html`: one page per office
- `style.css`: colors and layout
- `script.js`: view switch, record search, report form
- State outlines on the map come from U.S. Census data via us-atlas (ISC license)
- `search.html`, `search-index.js`: site search and the page text it uses.
  If you change the wording on a page, update `search-index.js` to match
- `404.html`: shown for mistyped addresses. If the repository is renamed, update the
  address in its `<base>` tag and in the `og:` tags on every page
- `assets/`: seal and fonts (Public Sans, Merriweather and Courier Prime, open licensed)
