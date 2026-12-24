"""Builds every page of the site. Run: python3 tools/build.py

v(public, cleared) writes a piece of text that differs between the two views.
r(text) blacks the text out in the public view.
"""
import os,sys,re,glob,hashlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import policies as PO
import re
OUT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/"
# The menu at the top of every page: address, heading, then the links that its arrow opens. Never list the hidden file.
NAV=[
("index.html","Home",[]),
("about.html","About the Department",[("about.html#mission","Mission"),("about.html#work","What we do"),("about.html#authority","Authority and jurisdiction"),("about.html#history","History"),("staff.html","Meet our staff"),("about.html#agencies","Other agencies"),("about.html#questions","Common questions")]),
("about.html#offices","Offices",[("office-director.html","Office of the Director"),("office-field-operations.html","Field Operations"),("office-recovery-and-collections.html","Recovery and Collections"),("office-survey-and-mapping.html","Survey and Mapping"),("office-public-information.html","Public Information"),("office-visitor-services.html","Visitor Services"),("office-facilities-and-grounds.html","Facilities and Grounds")]),
("records.html","Reading Room",[("records.html","Case files"),("annual-report.html","2026 annual report"),("interagency.html","Interagency letters"),("handbook.html","Employee handbook"),("records-requests.html","Records Requests")]),
("map.html","Map",[("map.html","Closures and visitor map"),("index.html#closures","Current closures"),("map.html#visit","Visitor details"),("office-visitor-services.html","Lost property")]),
("notices.html","Notices",[("notices.html","Current notices"),("notices.html#earlier","Earlier notices"),("notices.html#about-notices","About notices")]),
("report.html","Submit a Report",[("index.html#reporting","What to do first"),("report.html#form","Report an observation"),("report.html#what","What to report"),("report.html#after","After you report"),("report.html#recent","Recent reports")]),
]
def section(f):
    """The heading in the top menu that a page belongs to."""
    if f.startswith("office-"): return "about.html#offices"
    if f.startswith("staff"): return "about.html"
    if f.startswith(("case-","annual-","interagency","handbook","records-requests")): return "records.html"
    return f
def menu(f):
    out=""
    for k,(h,n,L) in enumerate(NAV):
        here=f' aria-current="{"page" if h==f else "true"}"' if h==section(f) else ""
        links="".join(f'<li><a href="{u}"{" aria-current=\"page\"" if u==f and u!=h and h==section(f) else ""}>{t}</a></li>' for u,t in L)
        more=f'<button class="more" type="button" aria-expanded="false" aria-controls="menu-{k}"><span class="sr">More in {n}</span></button><ul id="menu-{k}">{links}</ul>' if L else ""
        out+=f'\n      <li><a href="{h}"{here}>{n}</a>{more}</li>'
    return out
def v(p,i): return f'<span class="pub">{p}</span><span class="int"> {i}</span>'
def r(t): return f'<span class="pub"><span class="bar" aria-hidden="true">{t}</span><span class="sr">[redacted]</span></span><span class="int reveal"> {t}</span>'
SITE="https://thegoldenlion1.github.io/department-of-anomalous-affairs/"
# The directory at the bottom of every page. Add new pages here. Never list the hidden file.
FOOTER=[
("The Department",[("about.html#mission","Mission"),("about.html#work","What we do"),("about.html#name","Name and purpose"),("about.html#authority","Authority and jurisdiction"),("about.html#history","History"),("staff.html","Meet our staff"),("about.html#agencies","Other agencies")]),
("Offices",[("about.html#offices","All offices"),("office-director.html","Office of the Director"),("office-field-operations.html","Field Operations"),("office-recovery-and-collections.html","Recovery and Collections"),("office-survey-and-mapping.html","Survey and Mapping"),("office-public-information.html","Public Information"),("office-visitor-services.html","Visitor Services"),("office-facilities-and-grounds.html","Facilities and Grounds")]),
("Case files",[("case-cold-ferry.html","Cold Ferry"),("case-bitter-fork.html","Bitter Fork Trail"),("case-station-island.html","Station Island"),("case-hollis-gap.html","Hollis Gap"),("case-tamsen-ridge.html","Tamsen Ridge"),("case-harrow-basin.html","Harrow Basin"),("case-pell-harbor.html","Pell Harbor"),("case-lantern-caves.html","Lantern Caves"),("case-quill-flat.html","Quill Flat"),("case-section-40.html","Section 40"),("case-marrow-swamp.html","Marrow Swamp"),("case-lakebed-compass.html","Brass compass"),("case-lake-ansel.html","Lake Ansel"),("case-saint-orrin.html","Saint Orrin Overlook"),("case-staff-guidance.html","Guidance on public inquiries")]),
("Records",[("records.html","Reading Room"),("annual-report.html","2026 annual report"),("interagency.html","Interagency letters"),("handbook.html","Employee handbook"),("records-requests.html","Records Requests")]),
("Public lands",[("index.html#closures","Current closures"),("map.html","Closures and visitor map"),("notices.html","Notices"),("office-visitor-services.html","Lost property"),("about.html#questions","Common questions")]),
("Report",[("index.html#reporting","What to do first"),("report.html","Submit a report"),("report.html#what","What to report"),("report.html#after","After you report"),("report.html#recent","Recent reports")]),
]
SKIP='<a class="skip" href="#main">Skip to main content</a>'
def heading(body):
    """Give plain page headings the dark band and seal used on the About and office pages."""
    return re.sub(r'<section class="pagehead( casehead)?">\n  <div class="wrap">\n(.*?)\n  </div>\n</section>',
        lambda m:f'<section class="pagehead{m[1] or ""} officehead">\n  <div class="wrap">\n    <div>\n{m[2]}\n    </div>\n    <img src="assets/seal.webp" alt="" width="840" height="840">\n  </div>\n</section>',body,flags=re.S)
def page(f,title,desc,body):
    body=heading(body)
    open(OUT+f,"w").write(f'''<!DOCTYPE html>
<html lang="en">
<head>
{"  <base href=\"/department-of-anomalous-affairs/\">" if f=="404.html" else ""}
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc} A work of fiction.">
{'  <meta name="robots" content="noindex">' if f==H.FILE else ""}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Department of Anomalous Affairs (fan fiction)">
  <meta property="og:title" content="{title.split(" | ")[0]}">
  <meta property="og:description" content="Fan fiction. A fictional federal agency set in the Marvel Cinematic Universe. Not a real government website.">
  <meta property="og:image" content="{SITE}assets/preview.jpg">
  <meta property="og:image:alt" content="Seal of the fictional Department of Anomalous Affairs, labeled as a work of fan fiction">
  <meta property="og:url" content="{SITE}{"" if f=="index.html" else f}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="assets/favicon.png">
  <link rel="stylesheet" href="style.css">
  <script>document.documentElement.classList.add("js");try{{if(localStorage.getItem("doa-view")==="cleared")document.documentElement.dataset.view="cleared"}}catch{{}}</script>
  {'<script src="search-index.js" defer></script>' if f=="search.html" else ""}
  <script src="script.js" defer></script>
</head>
<body>
{"" if f=="404.html" else SKIP}
<details class="notice" id="top">
  <summary class="wrap">This is a fictional website, not a real government agency. <u>Here’s how you know</u></summary>
  <p class="wrap">The Department of Anomalous Affairs does not exist. It is a fan-made agency set in the Marvel Cinematic Universe. Real U.S. government websites use addresses ending in .gov or .mil. The places, people and records here are invented.</p>
</details>
<header class="mast">
  <div class="wrap">
    <a class="brand" href="index.html">
      <img src="assets/seal-small.webp" alt="" width="60" height="60">
      <span><b>Department of Anomalous Affairs</b><span>U.S. Department of the Interior</span></span>
    </a>
    <form class="sitesearch" action="search.html" role="search"><label class="sr" for="site-q">Search the site</label><input id="site-q" type="search" name="q" placeholder="Search" autocomplete="off"><button type="submit">Search</button></form>
    <button class="view" type="button"><span class="orb" aria-hidden="true"></span>{v("See the cleared view","Return to public view")}</button>
    <button class="menu" type="button" aria-expanded="false" aria-controls="menu-links">Menu</button>
  </div>
</header>
<nav class="mainnav" aria-label="Main">
  <div class="wrap">
    <ul id="menu-links">{menu(f)}
    </ul>
  </div>
</nav>
<p class="clearance"><span class="wrap">{v("Public information","Cleared personnel only. Do not leave this page unattended.")}</span></p>
<main id="main">
{body.strip()}{PO.reviewed(f,v)}
{"" if f=="404.html" else '<p class="wrap backtotop"><a href="#top">Back to top</a></p>'}
</main>
<footer>
  <div class="wrap directory">
    {"".join(f'<nav aria-label="{h}"><h2>{h}</h2>'+"".join(f'<a href="{u}">{n}</a>' for u,n in L)+"</nav>" for h,L in FOOTER)}
  </div>
  <div class="wrap identity">
    <img src="assets/seal-small.webp" alt="" width="80" height="80" loading="lazy">
    <div>
      <p><strong>Department of Anomalous Affairs</strong></p>
      <p>{v("Managing public lands in the national interest.","Personnel viewing this line are considered on duty.")}</p>
      <p>This is a work of fan fiction. It is not affiliated with or endorsed by the U.S. Department of the Interior, any government agency, Marvel or Disney.</p>
      <nav class="policies" aria-label="Policies"><a href="privacy.html">Privacy</a><a href="accessibility.html">Accessibility</a><a href="records-requests.html">Records Requests</a></nav>
    </div>
  </div>
</footer>
</body>
</html>
''')
import sys,os;sys.path.insert(0,os.path.dirname(__file__));import cases as C,notices as N
CS=C.cases(v,r)
def rows(items): return '<ul class="rows">\n'+"\n".join(f'  <li>\n    <div>{a}</div>\n    <div>{b}</div>\n  </li>' for a,b in items)+'\n</ul>'

import hometext,hiddenfile as H
page("index.html","Department of Anomalous Affairs","Closures and public information from the Department of Anomalous Affairs.",hometext.page(v,rows,N.latest(v),len(CS)))

import offices as O
OF=O.data(v)
offices=[
("Office of the Director",v("Sets policy and coordinates the work of the Department.","Approves all containment orders. Decides what is never mentioned again.")),
("Field Operations",v("Maintains perimeter fencing, signage and access roads on Department-managed land.","Responds first to all incidents. Secures the perimeter before local authorities arrive.")),
("Recovery and Collections",v("Preserves objects of historical interest recovered from federal land.","Removes and contains artifacts. Items must be stored separately. This requirement has no exceptions.")),
("Survey and Mapping",v("Maintains accurate and current maps of public land.","Monitors locations that change in size and removes them from published maps.")),
("Public Information",v("Responds to inquiries from visitors, the press and elected officials.","Prepares all weather balloon statements. Recipient of four internal commendations.")),
("Visitor Services",v("Helps visitors to plan a visit, find lost property and get home safely.","Looks after everyone who came back different.")),
("Facilities and Grounds",v("Looks after the Department’s buildings, keys, heating and supplies.","Looks after a building that keeps adding rooms.")),
]
OS={o["name"]:o["slug"] for o in OF}
import abouttext as AB
def prose(items): return rows([(f"<h3>{a}</h3>",f"<p>{v(p,i)}</p>") for a,p,i in items])
page("about.html","About the Department | Department of Anomalous Affairs","What the Department of Anomalous Affairs does and how it is organized.",f'''
<section class="pagehead officehead">
  <div class="wrap">
    <div>
    <h1>About the Department</h1>
    <p>{v("The Department of Anomalous Affairs is the federal agency responsible for the safe management of public lands affected by unusual conditions. It has operated within the U.S. Department of the Interior since 1947.","The Department of Anomalous Affairs is the federal agency responsible for extraordinary discoveries on American soil. It recovers what can be moved, guards what cannot, and conceals both.")}</p>
    </div>
    <img src="assets/seal.webp" alt="" width="840" height="840">
  </div>
</section>
<section>
  <div class="wrap office aboutpage">
    <div class="panel glance">
      <h2>At a glance</h2>
    <dl class="facts">
      <div><dt>Established</dt><dd>1947</dd></div>
      <div><dt>Parent agency</dt><dd>U.S. Department of the Interior</dd></div>
      <div><dt>Director</dt><dd><a href="office-director.html">Constance Amory</a></dd></div>
      <div><dt>Personnel</dt><dd>{v("235 employees","235 employees, plus one")}</dd></div>
      <div class="wide"><dt>{v("Areas under advisory","Sites under control")}</dt><dd>{v("Four","Five")}</dd></div>
      <div class="wide"><dt>Reports received in 2026</dt><dd>{v("1,204","1,204, or 1,205")}</dd></div>
      <div class="wide"><dt>Records released</dt><dd><a href="records.html">Fifteen</a></dd></div>
      <div class="wide"><dt>Organization</dt><dd><ul class="orglist">{"".join(f'<li><a href="office-{s}.html">{n}</a></li>' for s,n in [("director","Office of the Director"),("field-operations","Field Operations"),("recovery-and-collections","Recovery and Collections"),("survey-and-mapping","Survey and Mapping"),("public-information","Public Information"),("visitor-services","Visitor Services"),("facilities-and-grounds","Facilities and Grounds")])}</ul></dd></div>
    </dl>
    </div>
    <nav class="panel toc" aria-label="On this page">
      <h2>On this page</h2>
      <ul class="sidelist"><li><a href="#mission">Mission</a></li><li><a href="#principles">Guiding principles</a></li><li><a href="#work">What the Department does</a></li><li><a href="#name">Name and purpose</a></li><li><a href="#authority">Authority and jurisdiction</a></li><li><a href="#history">History</a></li><li><a href="#offices">Offices of the Department</a></li><li><a href="#agencies">Relations with other agencies</a></li><li><a href="#questions">Frequently asked questions</a></li></ul>
    </nav>
    <div class="office-main">
    <h2 id="mission">Mission</h2>
    {" ".join(f"<p>{v(p,i)}</p>" for p,i in AB.MISSION)}
    <h2 id="principles">Guiding principles</h2>
{prose(AB.PRINCIPLES)}
    <h2 id="work">What the Department does</h2>
{prose(AB.WORK)}
    <h2 id="name">Name and purpose</h2>
{rows([(f"<h3>{a}</h3>",f"<p>{v(p,i)}{x}</p>") for a,p,i,x in AB.WHY])}
    <p><a href="report.html">Submit a report</a></p>
    <h2 id="authority">Authority and jurisdiction</h2>
    <p>{v(*AB.AUTHORITY_INTRO)}</p>
{prose(AB.AUTHORITY)}
    <h2 id="history">History</h2>
    <p>{v(*AB.HISTORY_INTRO)}</p>
    <p>{v("Select a year to read more.","Select a year to read what happened.")}</p>{AB.history(v)}
    <h2 id="offices">Offices of the Department</h2>
{rows([(f'<h3><a href="office-{OS[n]}.html">{n}</a></h3>',f'<p>{v(*AB.OFFICES[n])}</p>') for n,_ in offices])}
    <p><a href="staff.html">Meet our staff</a></p>
    <h2 id="agencies">Relations with other agencies</h2>
    <p>{v(*AB.AGENCIES_INTRO)}</p>
{AB.agencies(v)}
    <p><a href="interagency.html">Read the interagency letters</a></p>
    <h2 id="questions">Frequently asked questions</h2>
    <p>{v('These are the questions that visitors ask most often. If yours is not here, the pages on <a href="notices.html">Notices</a>, <a href="map.html">closures</a> and <a href="report.html">reports</a> may help. Select a question to read the answer.','These are the approved answers. The second version is for staff, so that they know what they are not saying. Select a question to read it.')}</p>{AB.faq(v)}
    </div>
    <div class="panel motto-box">
      <h2>Motto of the Department</h2>
      <p lang="la"><em>In tenebris laboramus ut lucem protegamus</em></p>
      <p>We work in the dark to protect the light. {v(*AB.MOTTO[0])}</p>
    </div>
  </div>
</section>''')

docs=[
("r-51","Incident",v("Cold Ferry weather balloon","The Cold Ferry object"),"1951","Alaska",f'''<p>At 6:40 a.m. a survey crew reported {r("a dark metal sphere")} above the refuge at about 900 feet. It cast {r("no shadow")}.</p><p>Two attempts to lower it by cable failed. The cable was {r("returned to us, neatly coiled")}.</p><p><strong>Finding:</strong> {v("Weather balloon.","Origin unknown. The object remains in place, and the flight ceiling is to be made permanent.")}</p>'''),
("r-53","Survey","Bitter Fork Trail inspection","1953","West Virginia",f'''<p>Six inspectors measured the trail on the same morning. It was four miles long on the way in and {r("six on the way out")}.</p><p>All six drew a map. {r("No two maps show the same trail, and one shows the inspectors")}.</p><p><strong>Finding:</strong> {v("Equipment error.","The equipment was accurate. The trail is not to be measured.")}</p>'''),
("r-56","Incident","Station Island arrival times","1956","Michigan",f'''<p>A survey crew sent to map the island found {r("open water")}. At noon, {r("the island arrived")}.</p><p>It has one resident, who {r("had already set out the right number of cups")}.</p><p><strong>Finding:</strong> {v("Morning fog.","Not fog. The island keeps to a timetable. Boats are to land after noon.")}</p>'''),
("r-57","Incident","Hollis Gap waiting room","1957","Pennsylvania",f'''<p>A railroad station closed on November 2, 1957. After the last train had left, the stationmaster found {r("one passenger, who said that it was the wrong train")}.</p><p>The ticket was examined and found to be {r("valid. There is no such train")}.</p><p><strong>Finding:</strong> {v("Out-of-date timetable.","The timetable is correct. The waiting room is to be kept warm.")}</p>'''),
("r-61","Incident","Tamsen Ridge weather reports","1961","Washington",f'''<p>A fire lookout closed in September 1961. Its evening weather report {r("continued to arrive, from a building with no radio in it")}.</p><p>Each report was compared with the weather and was correct {r("for the following day")}.</p><p><strong>Finding:</strong> {v("Delayed signal.","Not delayed. If anything, early. The log is to be continued.")}</p>'''),
("r-62","Survey","Harrow Basin audio survey","1962","Wyoming",f'''<p>Microphones were placed at six points around the basin for nine nights. All six recorded {r("the same voice")}, at the same volume, regardless of distance.</p><p>On the ninth night it {r("read out the names of the survey crew")}.</p><p><strong>Finding:</strong> {v("Wind.","Not wind. Tape 6 must not be played in a closed room.")}</p>'''),
("r-67","Incident","Pell Harbor light sightings","1967","Maine",f'''<p>Several fishing crews reported a light at the former Pell Harbor station. The tower was taken down in 1938, and the light {r("is still on")}.</p><p>The light flashes once every eight seconds. Crews who follow it {r("have always reached the harbor")}.</p><p><strong>Finding:</strong> {v("Reflection.","Not a reflection. The light is to be left on the charts.")}</p>'''),
("r-74","Survey","Lantern Caves depth measurements","1974","New Mexico",f'''<p>The lower level measured 212 feet at the start of the week and {r("219 feet")} by Friday. Instruments were checked and found to be accurate.</p><p>The crew recommends {r("that it not be measured again, as it seems to respond")}.</p><p><strong>Finding:</strong> {v("Measurement error.","Growth is linked to observation. The survey program has ended.")}</p>'''),
("r-77","Survey","Quill Flat boundary marker","1977","Texas",f'''<p>A boundary marker was found eleven feet from its recorded position and was put back. It was found out of position {r("again in October, and again in March, with the concrete")}.</p><p>It has been corrected 31 times. {r("The marker was right each time")}.</p><p><strong>Finding:</strong> {v("Soil movement.","Correct, but there was more of it than we thought. Do not move the marker.")}</p>'''),
("r-79","Incident","Section 40 ringing reports","1979","Kansas",f'''<p>An inspector reported a ringing sound in an open field. It came from {r("a telephone, and there is no telephone")}. The utility company found {r("no line within nine miles")}.</p><p>On the second occasion, a member of the field team {r("answered it")}.</p><p><strong>Finding:</strong> {v("Utility line fault.","Not a utility line. Personnel must not say hello.")}</p>'''),
("r-84","Incident","Marrow Swamp footprints","1984","Georgia",f'''<p>A ranger found a line of {r("bare")} footprints beside the boardwalk. It began {r("in the middle of the swamp, in six feet of water")}, and led to the parking area.</p><p>A new line appears each month. {r("No two belong to the same person")}.</p><p><strong>Finding:</strong> {v("Visitors leaving the boardwalk.","Not visitors. Leave a towel.")}</p>'''),
("r-88","Recovery","Item 88-014, found in a dry lakebed","1988","Nevada",f'''<p>A ranger recovered a brass compass from the lakebed. The needle {r("does not point north. It points to whoever held it last")}.</p><p>Storage: {r("lead-lined drawer, facing the wall")}.</p><p><strong>Finding:</strong> {v("Lost property. No claim received.","Contained. Ranger’s request for transfer approved.")}</p>'''),
("r-93","Incident","Lake Ansel ice hut","1993","Minnesota",f'''<p>An ice fishing hut was reported in the middle of the lake. The ice was {r("one inch thick")}, and there were {r("no tracks")}.</p><p>A crew watched from the shore. Inside, {r("cards had been dealt for each of them")}.</p><p><strong>Finding:</strong> {v("Abandoned hut.","Not abandoned. Not to be visited, even if asked.")}</p>'''),
("r-03","Incident","Saint Orrin missing tour group","2003","Utah",f'''<p>A party of fourteen left the overlook at 8:15 p.m. and returned at 8:20 p.m. with {r("fifteen people")}. All of them had {r("valid tickets")}.</p><p>All members of the party stated that nothing was wrong.</p><p><strong>Finding:</strong> {v("Clerical error at the ticket desk.","The additional individual has not been identified. Annual check-ins continue.")}</p>'''),
("r-12","Guidance","Guidance on public inquiries","2012","All offices",f'''<p>Since the events in New York, the public has become more receptive to unusual explanations. Personnel are therefore directed to {r("make all ordinary explanations less interesting")}.</p><p>Approved topics: drainage, bats, permit backlogs. Retired topic: {r("swamp gas")}.</p><p><strong>Status:</strong> {v("Routine communications policy.","In force. Drainage remains the preferred explanation.")}</p>'''),
]
# title, number, public text, cleared text, facts (label, public, cleared). Keep the pencil note on Survey equipment
PENDING=[
("Storage arrangements, 1952","DOA-52-001",
 "Describes how the Department’s first storage rooms were set out and why each object is kept separately. The report includes a statement from the night staff and a floor plan, which is being compared with later drawings before it is released.",
 "Two items, one room, one night. The night watchman’s statement is in his handwriting, and so is the reply. The items were separated in the morning by four people, none of whom would say which of them had opened the door. By then there was no door.",
 [("Type","Incident, Form 12","Incident, Form 12"),("Length","Eleven pages","Eleven pages. Nine are the statement"),("Held by","Recovery and Collections","Recovery and Collections, in two halves"),("Reason","Checking of floor plan","The plan shows a room that we no longer have"),("Under review since","2014","1952"),("Next review","June 2027","When the knocking stops")]),
("Portrait inventory, 1971","DOA-71-002",
 "Lists the portraits and framed photographs displayed at headquarters, with their size, condition and position. It was prepared when the hallway was repainted. Several photographs in the report have faded and are being replaced with clear copies.",
 "Lists every portrait in the building, and one more frame than there are portraits. The count was done three times on the same afternoon. The clerk was then asked to stop counting and to go home, and was given the following day off.",
 [("Type","Survey, Form 20","Survey, Form 20"),("Length","Six pages","Six pages, and a blank one"),("Held by","Office of the Director","Office of the Director, face down"),("Reason","Replacement of photographs","The new photographs fade at the same rate"),("Under review since","2014","1971"),("Next review","September 2027","Not discussed")]),
("Survey equipment, 1974","DOA-74-007",
 "Records the equipment issued to survey crews in the spring of 1974, with dates of issue and return. The file is on loan to another office within the Department, and will be reviewed when it has been returned to Central records.",
 "Signed out by C. Amory in 2014. Not returned. Central records sends a reminder each year, and each year it is answered on the same day, politely, with the word no. "+H.CLUES["reading_room"],
 [("Type","Survey, Form 20","Survey, Form 20"),("Length","Four pages","Four pages, when it was last seen"),("Held by","On loan","C. Amory"),("Reason","Awaiting return","Awaiting return"),("Under review since","2014","2014"),("Next review","May 2027","Every May, by request")]),
]
TYPES=[
("Incident","Form 12","Describes an event reported by visitors or personnel.","Describes what happened, then what will be said to have happened."),
("Survey","Form 20","Presents measurements and observations made at a site.","Presents measurements made at a site, and whether the site objected."),
("Recovery","Form 31","Describes an object found on public land and its condition.","Describes an object, where it is kept, and what it must not be kept near."),
("Guidance","Form 4","Sets out how personnel should carry out their work.","Written after it was carried out differently, once."),
]
kinds=["Incident","Survey","Recovery","Guidance"]
NO={c["rid"]:c["no"] for c in CS}
SL={c["rid"]:c["slug"] for c in CS}
dhtml="\n".join(f'''    <details class="doc" id="{i}" data-kind="{k}">
      <summary><b>{t}</b><span class="meta">{k}, {y}, {p}<br>Case {NO[i]}</span></summary>
      <div>{b}<p><a href="case-{SL[i]}.html">Open the full case file</a></p></div>
    </details>''' for i,k,t,y,p,b in docs)
page("records.html","Reading Room | Department of Anomalous Affairs","Released records of the Department of Anomalous Affairs.",f'''
<section class="pagehead">
  <div class="wrap">
    <h1>Reading Room</h1>
    <p>{v("The following records have been approved for public release, although certain details have been withheld to protect personal privacy.","The following records are unredacted. Personal privacy was not a factor in the original redactions.")}</p>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="filters">
      <label>Search by name, place or case number<input type="search" id="q" autocomplete="off"></label>
      <label>Type<select id="kind"><option value="">All types</option>{"".join(f"<option>{k}</option>" for k in kinds)}</select></label>
    </div>
    <p id="count" class="meta" role="status"></p>
{dhtml}
  </div>
</section>
<section>
  <div class="wrap">
    <h2>Other publications</h2>
{rows([('<h3><a href="annual-report.html">2026 annual report</a></h3>',f'''<p>{v("The Department publishes a summary of its work each year, including personnel, reports received and spending.","The Department publishes a summary of its work each year. The totals should not be read aloud.")}</p>'''),
('<h3><a href="interagency.html">Interagency letters</a></h3>',f'''<p>{v("Letters and memos on matters shared with other agencies, including permits, cleanup and road closures.","Letters and memos to and from S.H.I.E.L.D., S.W.O.R.D. and Damage Control. Most of them did not take our advice.")}</p>'''),
('<h3><a href="handbook.html">Employee handbook</a></h3>',f'''<p>{v("The rules that apply to all Department personnel, with the year each was added.","The rules that apply to all Department personnel. Compare the years with the case files.")}</p>''')])}
  </div>
</section>
<section>
  <div class="wrap">
    <h2>{v("Records under review","Records that will not be released")}</h2>
    <p>{v("The following records are not yet available. A record is under review while it is being repaired, checked for personal details or compared with other files. Each one is considered again once a year, and those that are ready are added to this page.","The titles below were published by mistake. Removing them would attract attention, so descriptions have been added to make them less interesting. Each one is considered again once a year, and the answer is no.")}</p>
{rows([(f"<h3>{t}</h3><p class='meta'>Case {n}</p>",f"<p>{v(p,i)}</p><dl class='facts closure'>"+"".join(f"<div><dt>{a}</dt><dd>{x if x==y else v(x,y)}</dd></div>" for a,x,y in q)+"</dl>") for t,n,p,i,q in PENDING])}
  </div>
</section>
<section>
  <div class="wrap">
    <h2>Types of record</h2>
{rows([(f"<h3>{t}</h3><p class='meta'>{n}</p>",f"<p>{v(p,i)}</p>") for t,n,p,i in TYPES])}
    <p>{v("To ask about other records, see <a href=\"records-requests.html\">Records Requests</a>.","Anyone who asks about other records should be directed to <a href=\"records-requests.html\">Records Requests</a>, where the matter will end.")}</p>
  </div>
</section>''')

import reporttext
page("report.html","Submit a report | Department of Anomalous Affairs","Report an unusual observation to the Department of Anomalous Affairs.",reporttext.page(v,rows))

for o in OF:
    page(f'office-{o["slug"]}.html',f'{o["name"]} | Department of Anomalous Affairs',f'{o["name"]}, Department of Anomalous Affairs.',O.body(o,OF,CS,v,dict(offices)))
page("search.html","Search results | Department of Anomalous Affairs","Search the Department of Anomalous Affairs.",f'''
<section class="pagehead">
  <div class="wrap">
    <h1>Search results</h1>
    <p id="search-count" role="status">Enter a name, place, office or case number in the search box.</p>
  </div>
</section>
<section>
  <div class="wrap">
    <ol class="results" id="search-results"></ol>
  </div>
</section>''')
page("404.html","Page not found | Department of Anomalous Affairs","Page not found.",f'''
<section class="pagehead">
  <div class="wrap">
    <h1>{v("This page does not exist","This page no longer exists")}</h1>
    <p>{v("The address may be incorrect, or the page may have been moved. The Department has no record of it.","It existed this morning. Do not ask where it went, and do not reload the page.")}</p>
    <p><a class="button" href="index.html">Return to the home page</a></p>
  </div>
</section>''')
page("notices.html","Notices | Department of Anomalous Affairs","Public notices from the Department of Anomalous Affairs.",N.page(v))
for p in PO.policies(v):
    page(p["file"]+".html",p["title"]+" | Department of Anomalous Affairs",p["title"]+" information for this site.",PO.body(p,v))
page(H.FILE,"Record not found | Department of Anomalous Affairs","No record matches this address.",H.page(v))
import handbook
page("handbook.html","Employee handbook | Department of Anomalous Affairs","The employee handbook of the Department of Anomalous Affairs.",handbook.page(v))
import staff
page("staff.html","Meet our staff | Department of Anomalous Affairs","Profiles of people who work at the Department of Anomalous Affairs.",staff.page(v))
import interagency
page("interagency.html","Interagency letters | Department of Anomalous Affairs","Letters between the Department of Anomalous Affairs and other agencies.",interagency.page(v,r))
import annual
page("annual-report.html","Annual report, 2026 | Department of Anomalous Affairs","The 2026 annual report of the Department of Anomalous Affairs.",annual.page(v,max(int(n["no"][5:]) for n in N.NOTICES if n["no"].startswith("2026-"))))
import mappage
page("map.html","Closures and visitor map | Department of Anomalous Affairs","Map of closures and advisories.",mappage.body(v))
for c in CS:
    page(f'case-{c["slug"]}.html',f'{c["title"]} | Department of Anomalous Affairs',f'Case file {c["no"]}: {c["title"]}.',C.render(c,v,CS))

import mkindex
mkindex.build()

# Give each design file a new address whenever it changes, so browsers never mix old and new versions.
ver={n:hashlib.sha256(open(OUT+n,"rb").read()).hexdigest()[:8] for n in ("style.css","script.js","search-index.js")}
for p in glob.glob(OUT+"*.html"):
    if p.endswith("doa-website.html"): continue
    t=open(p).read()
    for n,x in ver.items(): t=t.replace(f'"{n}"',f'"{n}?v={x}"')
    open(p,"w").write(t)
