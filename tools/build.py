"""Builds every page of the site. Run: python3 tools/build.py

v(public, cleared) writes a piece of text that differs between the two views.
r(text) blacks the text out in the public view.
"""
import os,sys,re,glob,hashlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import policies as PO
import re
OUT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/"
NAV=[("index.html","Home"),("about.html","About the Department"),("records.html","Reading Room"),("map.html","Closures Map"),("notices.html","Notices"),("report.html","Submit a Report")]
def v(p,i): return f'<span class="pub">{p}</span><span class="int"> {i}</span>'
def r(t): return f'<span class="pub"><span class="bar" aria-hidden="true">{t}</span><span class="sr">[redacted]</span></span><span class="int reveal"> {t}</span>'
SITE="https://thegoldenlion1.github.io/department-of-anomalous-affairs/"
SKIP='<a class="skip" href="#main">Skip to main content</a>'
def heading(body):
    """Give plain page headings the dark band and seal used on the About and office pages."""
    return re.sub(r'<section class="pagehead( casehead)?">\n  <div class="wrap">\n(.*?)\n  </div>\n</section>',
        lambda m:f'<section class="pagehead{m[1] or ""} officehead">\n  <div class="wrap">\n    <div>\n{m[2]}\n    </div>\n    <img src="assets/seal.webp" alt="" width="840" height="840">\n  </div>\n</section>',body,flags=re.S)
def page(f,title,desc,body):
    body=heading(body)
    nav="\n    ".join(f'<a href="{h}"{" aria-current=\"page\"" if h==f or (h=="records.html" and f.startswith(("case-","annual-","interagency","handbook"))) or (h=="about.html" and f.startswith("office-")) else ""}>{n}</a>' for h,n in NAV)
    open(OUT+f,"w").write(f'''<!DOCTYPE html>
<html lang="en">
<head>
{"  <base href=\"/department-of-anomalous-affairs/\">" if f=="404.html" else ""}
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc} A work of fiction.">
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
<details class="notice">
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
    <div id="menu-links">
    {nav}
    </div>
  </div>
</nav>
<p class="clearance"><span class="wrap">{v("Public information","Cleared personnel only. Do not leave this page unattended.")}</span></p>
<main id="main">
{body.strip()}{PO.reviewed(f,v)}
</main>
<footer>
  <div class="wrap directory">
    <nav aria-label="The Department"><h2>The Department</h2><a href="about.html#mission">Mission</a><a href="about.html#name">Name and purpose</a><a href="about.html#history">History</a><a href="about.html#authority">Authority and jurisdiction</a><a href="about.html#offices">Offices</a><a href="about.html#agencies">Other agencies</a><a href="about.html#questions">Questions</a></nav>
    <nav aria-label="Public lands"><h2>Public lands</h2><a href="index.html#closures">Current closures</a><a href="map.html">Closures map</a><a href="notices.html">Notices</a></nav>
    <nav aria-label="Records"><h2>Records</h2><a href="records.html">Reading Room</a><a href="annual-report.html">2026 annual report</a><a href="interagency.html">Interagency letters</a><a href="handbook.html">Employee handbook</a><a href="case-staff-guidance.html">Guidance on public inquiries</a></nav>
    <nav aria-label="Report"><h2>Report</h2><a href="index.html#reporting">What to do first</a><a href="report.html">Submit a report</a></nav>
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

closures=[
("Harrow Basin","Wyoming","Closed until further notice","This area is closed for scheduled trail maintenance. Visitors may observe temporary fencing and low-level equipment noise.","No equipment is present. The hum resumed on March 9 and rises in pitch when personnel approach. Maintain a distance of 400 yards."),
("Lantern Caves","New Mexico","Lower level closed","The lower level is closed for the bat roosting season. The upper galleries remain open for guided tours.","The lower level is now eleven feet deeper than recorded in the 1974 survey. No bats have been observed since that date."),
("Cold Ferry Wildlife Refuge","Alaska","Closed to aircraft","This airspace is restricted to protect nesting birds. Pilots must observe the posted flight ceiling.","The object remains stationary at 900 feet and has not moved since 1951. Birds avoid the area."),
("Saint Orrin Overlook","Utah","Open, daylight only","The ground is uneven and unlit after sunset. Visitors must return to their vehicles by dusk.","After sunset, the overlook faces a different valley. Personnel must count their party before departure."),
]
ST={"Harrow Basin":"Active containment. Reopened March 9.","Lantern Caves":"Active containment. One person unaccounted for.","Cold Ferry Wildlife Refuge":"Active containment. Object still in place.","Saint Orrin Overlook":"Restricted. Annual check-ins continue."}
CL={"Harrow Basin":"harrow-basin","Lantern Caves":"lantern-caves","Cold Ferry Wildlife Refuge":"cold-ferry","Saint Orrin Overlook":"saint-orrin"}
page("index.html","Department of Anomalous Affairs","Closures and public information from the Department of Anomalous Affairs.",f'''
<section class="hero">
  <div class="wrap">
    <img src="assets/seal.webp" width="840" height="840" alt="Seal of the Department of Anomalous Affairs: a bison on a plain beneath an eclipse over mountains">
    <div>
      <h1>{v("Managing public lands in the national interest","Securing what the public must not find")}</h1>
      <p>{v("The Department of Anomalous Affairs administers areas of federal land that require specialized management, so that the public may safely enjoy the remainder.","The Department locates, secures and conceals extraordinary discoveries on American soil. Closures are attributed to trail maintenance unless otherwise directed.")}</p>
      <a class="button" href="#closures">View current closures</a>
      <p class="motto"><span lang="la">In tenebris laboramus ut lucem protegamus</span><br>We work in the dark to protect the light.</p>
    </div>
  </div>
</section>
<section class="figures">
  <div class="wrap">
    <dl class="stats">
      <div><dt>Year established</dt><dd>1947</dd></div>
      <div><dt>{v("Areas under advisory","Sites under control")}</dt><dd>{v("4","5")}</dd></div>
      <div><dt>{v("Records released","Records made uninteresting")}</dt><dd>{len(CS)}</dd></div>
      <div><dt>{v("Requests answered in 2026","Requests denied in 2026")}</dt><dd>{v("164","163")}</dd></div>
    </dl>
  </div>
</section>
<section id="closures">
  <div class="wrap">
    <h2>{v("Current closures","Active containment sites")}</h2>
    <p>{v("The following areas are closed or subject to restricted access. Visitors must comply with all posted signs.","The following sites are under Department control. Personnel must not read this section aloud on site.")}</p>
{rows([(f'<h3>{n}</h3><p class="meta">{s}</p>',f'<p class="status">{v(st,ST[n])}</p><p>{v(p,i)}</p><p class="int"><a href="case-{CL[n]}.html">Read the {n} case file</a></p>') for n,s,st,p,i in closures])}
    <p><a href="map.html">See these on a map</a></p>
  </div>
</section>
{N.latest(v)}<section>
  <div class="wrap">
    <h2>About the Department</h2>
    <p>{v("Since 1947, the Department has worked within the U.S. Department of the Interior to keep public lands safe, accessible and well documented. Its 235 employees support land managers in every region of the country. They serve in the <a href=\"office-director.html\">Office of the Director</a>, <a href=\"office-field-operations.html\">Field Operations</a>, <a href=\"office-recovery-and-collections.html\">Recovery and Collections</a>, <a href=\"office-survey-and-mapping.html\">Survey and Mapping</a>, and <a href=\"office-public-information.html\">Public Information</a>.","Since 1947, the Department has operated within the U.S. Department of the Interior without public notice. Its 235 employees serve in the <a href=\"office-director.html\">Office of the Director</a>, <a href=\"office-field-operations.html\">Field Operations</a>, <a href=\"office-recovery-and-collections.html\">Recovery and Collections</a>, <a href=\"office-survey-and-mapping.html\">Survey and Mapping</a>, and <a href=\"office-public-information.html\">Public Information</a>. Most of their neighbors believe they inspect culverts.")}</p>
    <p><a href="about.html">Read about the Department</a></p>
  </div>
</section>
<section>
  <div class="wrap two">
    <div>
      <h2 id="reporting">Reporting an unusual discovery</h2>
      <ol class="plain">
        <li>Do not touch, move or name the item.</li>
        <li>Leave the area by the route you entered. {v("Remain on marked trails.","If that route no longer exists, remain in place and await personnel.")}</li>
        <li>Submit a report to the Department. {v("Most reports have an ordinary explanation.","An ordinary explanation will be assigned.")}</li>
      </ol>
      <a class="button" href="report.html">Submit a report</a>
    </div>
    <div class="panel">
      <h2>From the Reading Room</h2>
      <p>The Department releases records to the public when they are {v("no longer considered sensitive","no longer considered believable")}.</p>
      <ul class="plain">
        <li><a href="case-cold-ferry.html">The Cold Ferry object, 1951</a></li>
        <li><a href="case-harrow-basin.html">Harrow Basin audio survey, 1962</a></li>
        <li><a href="case-staff-guidance.html">Guidance on public inquiries, 2012</a></li>
        <li><a href="annual-report.html">Annual report, 2026</a></li>
      </ul>
    </div>
  </div>
</section>''')

import offices as O
OF=O.data(v)
offices=[
("Office of the Director",v("Sets policy and coordinates the work of the Department.","Approves all containment orders. Decides what is never mentioned again.")),
("Field Operations",v("Maintains perimeter fencing, signage and access roads on Department-managed land.","Responds first to all incidents. Secures the perimeter before local authorities arrive.")),
("Recovery and Collections",v("Preserves objects of historical interest recovered from federal land.","Removes and contains artifacts. Items must be stored separately. This requirement has no exceptions.")),
("Survey and Mapping",v("Maintains accurate and current maps of public land.","Monitors locations that change in size and removes them from published maps.")),
("Public Information",v("Responds to inquiries from visitors, the press and elected officials.","Prepares all weather balloon statements. Recipient of four internal commendations.")),
]
OS={o["name"]:o["slug"] for o in OF}
WORK=[
("Assessment","Reports from the public and from land managers are reviewed, and conditions on site are evaluated.","Every report is reviewed within one hour. Most are ordinary. The Department exists for the remainder."),
("Access management","Areas are closed or restricted when conditions present a risk to visitors.","Areas are closed when conditions present a risk to visitors, or when visitors present a risk to the site."),
("Preservation","Objects recovered from federal land are cataloged and placed in secure storage.","Objects that can be moved are placed in separate storage. Objects that cannot be moved are placed under guard."),
("Public information","Findings are published in the Reading Room once review is complete.","An ordinary explanation is issued within one day. Findings are published once they have been made uninteresting."),
]
HISTORY=[
("1947","The Department is established within the Department of the Interior. It begins with two offices, Field Operations and Survey and Mapping, and is assigned to remote land in the western states.","The Department is established with nine employees and no public announcement. Its first task is to find out how many similar discoveries other agencies have already made. The list runs to 31 pages."),
("1951","The Office of Public Information opens in response to growing visitor interest. It publishes the Department’s first visitor notices and flight advisories.","The Cold Ferry object is reported in August. Attempts to lower it fail, and Public Information is formed to explain it. Its first weather balloon statement is used without changes for the next eleven years."),
("1952","Recovery and Collections is formed to care for objects of historical interest found on federal land. The Department’s first secure storage facility opens the same year.","Recovery and Collections is formed after two items are stored in the same room overnight. The room is no longer in use. Its door has been removed from the building plans."),
("1962","The Department completes an acoustic survey of Harrow Basin, Wyoming, as part of a wider study of wind conditions.","A voice at Harrow Basin reads out the names of the survey crew and one name nobody knows. The Department begins keeping a list of people it has not met yet."),
("1974","Survey standards are revised to improve accuracy. The lower level of Lantern Caves is closed to protect roosting bats.","Chief Surveyor Edith Sorrel does not return from Lantern Caves. An eleven-day search finds only her line. Repeat measurement is prohibited, and her position is held open."),
("1988","The Department expands its lost property program and introduces a single numbering system for all recovered objects.","Edith Sorrel’s compass is found in Nevada, hundreds of miles from where she was last seen. The ranger who finds it is the fifth name from the Harrow Basin recording."),
("1991","Walter Bexley is appointed Acting Director of Survey and Mapping. The office begins converting its historical survey notes to digital records.","Walter Bexley is appointed Acting Director of Survey and Mapping. While copying Edith Sorrel’s notes, staff find three pages dated after her disappearance. The conversion is stopped."),
("2003","Visitor count procedures are updated at scenic overlooks. June Whitlock is appointed Director of Public Information.","Fourteen people walk to Saint Orrin Overlook and fifteen return. At the same moment, the compass moves for the first time in fifteen years. Visitor counts become mandatory."),
("2012","New guidance is issued on responding to public inquiries, following a sharp rise in calls to the Department.","The events in New York make unusual explanations easier to believe, which makes concealment more difficult. Drainage is adopted as the preferred explanation."),
("2014","Constance Amory is appointed Director. The Department begins a review of its historical records and expands the Reading Room.","Constance Amory is appointed Director. On her first day, she requests every file on Edith Sorrel. She returns all but one."),
("2018","Opening hours are reduced at several sites because of staffing. All closures remain in effect.","Half of all living things vanish. The Department loses 116 of its 231 employees and has 116 left. The gates stay closed."),
("2023","Regular hours resume. The Department welcomes back returning personnel and replaces their parking permits.","All 116 return. Survey and Mapping has five years of finished surveys that nobody remembers writing."),
("2026","The Department continues to manage closures in four states and responds to reports from across the country.","The hum at Harrow Basin resumes on March 9 after decades of silence. Personnel are listening for names."),
]
WHY=[
("Why “Anomalous”?","In land management, an anomaly is a measurement or condition that differs from what was expected. Examples include a change in water level, an irregular survey reading or an unfamiliar sound. The Department was established to look into such findings.","The name was chosen in 1947 because it was accurate. A more ordinary name was considered. It was decided that the truth, printed on a sign, would not be believed.",""),
("Why caves?","Caves change over time. Water, shifting rock and wildlife can all affect visitor safety, and conditions underground are difficult to observe from the surface. The Department measures these changes and closes areas when necessary.","Much of what the Department looks for is underground. A cave can be closed with one gate, and few visitors ask to see the lower level. The Department no longer measures the changes. See <a href=\"case-lantern-caves.html\">Lantern Caves</a>.",""),
("Why report unusual behavior?","Visitors often notice a change before personnel do. An animal acting strangely, a sound with no clear source or a trail that does not match the map may be an early sign of a hazard. Most reports have an ordinary explanation, and every report is welcome.","Visitors often notice a change before personnel do. Some changes begin only once they are noticed. A witness who has filled out a form also rarely feels the need to tell anyone else."," Anyone in immediate danger should contact local emergency services first."),
]
FAQ=[
("Does the Department manage national parks?","No. The Department supports land managers where specialized assistance is required.","No. The Department manages what is underneath, above or occasionally inside them."),
("Why is an area closed?","Closures are made for visitor safety, maintenance or wildlife protection. Reasons are posted at each site and on the <a href=\"map.html\">closures map</a>.","The posted reason is never the reason. Refer to the case file."),
("May I enter a closed area?","No. Closures apply to all visitors, at all times.","No. If a visitor has already entered, confirm that the same visitor has come out."),
("Why have I not heard of the Department?","The Department’s work is largely administrative and rarely attracts attention.","This is the intended result."),
("How are personnel hired?","Vacancies are filled from within the federal service. Applications are not accepted at this time.","Candidates are contacted by the Department. Several have been contacted before they were born."),
("How do I report an unusual observation?","Use the <a href=\"report.html\">report form</a>. Do not touch, move or name the item.","Direct the witness to the <a href=\"report.html\">report form</a>, then to the parking lot."),
]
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
      <div class="wide"><dt>Organization</dt><dd><ul class="orglist">{"".join(f'<li><a href="office-{s}.html">{n}</a></li>' for s,n in [("director","Office of the Director"),("field-operations","Field Operations"),("recovery-and-collections","Recovery and Collections"),("survey-and-mapping","Survey and Mapping"),("public-information","Public Information")])}</ul></dd></div>
    </dl>
    </div>
    <nav class="panel toc" aria-label="On this page">
      <h2>On this page</h2>
      <ul class="sidelist"><li><a href="#mission">Mission</a></li><li><a href="#work">What the Department does</a></li><li><a href="#name">Name and purpose</a></li><li><a href="#authority">Authority and jurisdiction</a></li><li><a href="#history">History</a></li><li><a href="#offices">Offices of the Department</a></li><li><a href="#agencies">Relations with other agencies</a></li><li><a href="#questions">Frequently asked questions</a></li></ul>
    </nav>
    <div class="office-main">
    <h2 id="mission">Mission</h2>
    <p>{v("The Department protects public lands that require specialized management. It identifies hazards, restricts access where necessary, preserves recovered objects, and provides the public with accurate and timely information.","The Department protects the public from what is found on public land, and protects what is found from the public. It identifies, secures, recovers and conceals. The fourth duty takes the most time.")}</p>
    <h2 id="work">What the Department does</h2>
{rows([(f"<h3>{a}</h3>",f"<p>{v(p,i)}</p>") for a,p,i in WORK])}
    <h2 id="name">Name and purpose</h2>
{rows([(f"<h3>{a}</h3>",f"<p>{v(p,i)}{x}</p>") for a,p,i,x in WHY])}
    <p><a href="report.html">Submit a report</a></p>
    <h2 id="authority">Authority and jurisdiction</h2>
      <p>The Department of the Interior oversees national parks, wildlife refuges and vast stretches of remote territory. {v("The Department carries out its duties within this jurisdiction.","Most anomalies occur in sparsely populated areas, where a road closure by a ranger is rarely questioned.")}</p>
      <p>{v("Department personnel work alongside land managers in every region of the country. Visitors may encounter them during routine operations.","This jurisdiction serves as institutional cover. A park closure requires no press conference, and a wildlife survey accounts for most helicopters.")}</p>
    <h2 id="history">History</h2>
    <p>{v("The Department was created within the Department of the Interior after the Second World War, as public use of remote federal land increased.","The Department was created in 1947, after several federal agencies reported similar discoveries and each assumed that another was responsible.")}</p>
{rows([(f"<h3>{a}</h3>",f"<p>{v(p,i)}</p>") for a,p,i in HISTORY])}
    <h2 id="offices">Offices of the Department</h2>
{rows([(f'<h3><a href="office-{OS[n]}.html">{n}</a></h3>',f'<p>{t}</p>') for n,t in offices])}
    <h2 id="agencies">Relations with other agencies</h2>
    <ul class="rows">
      <li><h3>S.H.I.E.L.D.</h3><p>{v("The Department has no record of a working relationship with this organization.","S.H.I.E.L.D. addressed threats to the world. The Department addresses what was already here. Prior notice was rarely given.")}</p></li>
      <li><h3>S.W.O.R.D.</h3><p>{v("Inquiries concerning space should be directed to the appropriate agency.","Objects in the sky fall under S.W.O.R.D. authority. Upon landing on federal land, they become the property of the Department.")}</p></li>
      <li><h3>Damage Control</h3><p>{v("Both agencies share a commitment to clean public spaces.","Damage Control cleans up what everyone saw. The Department cleans up what nobody can know was there.")}</p></li>
    </ul>
    <p><a href="interagency.html">Read the interagency letters</a></p>
    <h2 id="questions">Frequently asked questions</h2>
    <dl class="faq">
      {" ".join(f"<dt>{q}</dt> <dd>{v(p,i)}</dd>" for q,p,i in FAQ)}
    </dl>
    </div>
    <div class="panel motto-box">
      <h2>Motto of the Department</h2>
      <p lang="la"><em>In tenebris laboramus ut lucem protegamus</em></p>
      <p>We work in the dark to protect the light. {v("The motto honors the Department’s work in cave conservation.","The motto does not refer to caves.")}</p>
    </div>
  </div>
</section>''')

docs=[
("r-51","Incident","The Cold Ferry object","1951","Alaska",f'''<p>At 06:40 a survey crew reported {r("a dark metal sphere")} above the refuge at about 900 feet. It cast {r("no shadow")}.</p><p>Two attempts to lower it by cable failed. The cable was {r("returned to us, neatly coiled")}.</p><p><strong>Finding:</strong> {v("Weather balloon.","Origin unknown. Object remains in place. Flight ceiling to be made permanent.")}</p>'''),
("r-62","Survey","Harrow Basin audio survey","1962","Wyoming",f'''<p>Microphones were placed at six points around the basin for nine nights. All six recorded {r("the same voice")}, at the same volume, regardless of distance.</p><p>On the ninth night it {r("read out the names of the survey crew")}.</p><p><strong>Finding:</strong> {v("Wind.","Not wind. Tape 6 must not be played in a closed room.")}</p>'''),
("r-67","Incident","Pell Harbor light sightings","1967","Maine",f'''<p>Several fishing crews reported a light at the former Pell Harbor station. The tower was {r("taken down in 1938")}.</p><p>The light flashes once every eight seconds. Crews who follow it {r("have always reached the harbor")}.</p><p><strong>Finding:</strong> {v("Reflection.","Not a reflection. The light is to be left on the charts.")}</p>'''),
("r-74","Survey","Lantern Caves depth measurements","1974","New Mexico",f'''<p>The lower level measured 212 feet at the start of the week and {r("219 feet")} by Friday. Instruments were checked and found to be accurate.</p><p>The crew recommends {r("that nobody measure it again, as it seems to respond")}.</p><p><strong>Finding:</strong> {v("Measurement error.","Growth is linked to observation. Survey program ended.")}</p>'''),
("r-79","Incident","Section 40 ringing reports","1979","Kansas",f'''<p>An inspector reported a ringing sound in {r("the middle of an empty field")}. The utility company found {r("no line within nine miles")}.</p><p>On the second occasion, a member of the field team {r("answered it")}.</p><p><strong>Finding:</strong> {v("Utility line fault.","Not a utility line. Personnel must not say hello.")}</p>'''),
("r-88","Recovery","Item 88-014, found in a dry lakebed","1988","Nevada",f'''<p>A ranger recovered one {r("brass compass")} from the lakebed. It does not point north. It points to {r("whoever held it last")}.</p><p>Storage: {r("lead-lined drawer, facing the wall")}.</p><p><strong>Finding:</strong> {v("Lost property. No claim received.","Contained. Ranger’s request for transfer approved.")}</p>'''),
("r-03","Incident","Saint Orrin missing tour group","2003","Utah",f'''<p>A party of fourteen left the overlook at 8:15 p.m. and returned at 8:20 p.m. with {r("fifteen people")}. All of them had {r("valid tickets")}.</p><p>All members of the party stated that nothing was wrong.</p><p><strong>Finding:</strong> {v("Clerical error at the ticket desk.","Additional individual not identified. Annual check-ins continue.")}</p>'''),
("r-12","Guidance","Guidance on public inquiries","2012","All offices",f'''<p>Since the events in New York, the public has become more receptive to unusual explanations. Personnel are therefore directed to {r("make all ordinary explanations less interesting")}.</p><p>Approved topics: drainage, bats, permit backlogs. Retired topic: {r("swamp gas")}.</p><p><strong>Status:</strong> {v("Routine communications policy.","In force. Drainage remains the preferred explanation.")}</p>'''),
]
PENDING=[
("Storage arrangements, 1952","DOA-52-001","Under review. Expected release date to be confirmed.","Two items, one room, one night. The night watchman’s statement is in his handwriting. So is the reply."),
("Trail inspection, 1953","DOA-53-006","Under review. The original is being repaired.","Six inspectors walked the trail. All six drew a map. No two maps show the same trail, and one shows the inspectors."),
("Portrait inventory, 1971","DOA-71-002","Under review. Photographs are being replaced.","Lists every portrait in the building. There is one more frame than there are portraits."),
("Survey equipment, 1974","DOA-74-007","Under review. Currently on loan within the Department.","Signed out by C. Amory in 2014. Four pages. Not returned."),
]
TYPES=[
("Incident","Form 12","Describes an event reported by visitors or personnel.","Describes what happened, then what will be said to have happened."),
("Survey","Form 20","Presents measurements and observations made at a site.","Presents measurements made at a site, and whether the site objected."),
("Recovery","Form 31","Describes an object found on public land and its condition.","Describes an object, where it is kept, and what it must not be kept near."),
("Guidance","Form 4","Sets out how personnel should carry out their work.","Written after somebody carried it out differently."),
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
    <p>{v("The following records have been approved for public release. Certain details have been withheld to protect personal privacy.","The following records are unredacted. Personal privacy was not a factor in the original redactions.")}</p>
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
    <h2>Annual report</h2>
    <p>{v("The Department publishes a summary of its work each year, including personnel, reports received and spending.","The Department publishes a summary of its work each year. The totals should not be read aloud.")}</p>
    <p><a href="annual-report.html">Read the 2026 annual report</a></p>
    <h2>Interagency letters</h2>
    <p>{v("Letters and memos on matters shared with other agencies, including permits, cleanup and road closures.","Letters and memos to and from S.H.I.E.L.D., S.W.O.R.D. and Damage Control. Most of them did not take our advice.")}</p>
    <p><a href="interagency.html">Read the interagency letters</a></p>
    <h2>Employee handbook</h2>
    <p>{v("The rules that apply to all Department personnel, with the year each was added.","The rules that apply to all Department personnel. Compare the years with the case files.")}</p>
    <p><a href="handbook.html">Read the employee handbook</a></p>
  </div>
</section>
<section>
  <div class="wrap">
    <h2>{v("Records under review","Records that will not be released")}</h2>
    <p>{v("The following records are not yet available. Titles are listed as a courtesy.","The titles below were published by mistake. Removing them would attract attention.")}</p>
{rows([(f"<h3>{t}</h3><p class='meta'>Case {n}</p>",f"<p>{v(p,i)}</p>") for t,n,p,i in PENDING])}
  </div>
</section>
<section>
  <div class="wrap">
    <h2>Types of record</h2>
{rows([(f"<h3>{t}</h3><p class='meta'>{n}</p>",f"<p>{v(p,i)}</p>") for t,n,p,i in TYPES])}
    <p>{v("To ask about other records, see <a href=\"records-requests.html\">Records Requests</a>.","Anyone who asks about other records should be directed to <a href=\"records-requests.html\">Records Requests</a>, where the matter will end.")}</p>
  </div>
</section>''')

RECENT=[
("December 19, 2026","Wisconsin","Lights on a lake at night","Explained as lanterns used for ice fishing.","There was no ice on the lake. The people fishing had not noticed."),
("December 11, 2026","Arizona","Footsteps on an empty trail","Explained as an echo.","The footsteps reached the trailhead nine minutes before the hiker did."),
("November 30, 2026","Oregon","Large animal near a parking area","Explained as a bison.","There are no bison in that part of Oregon. It had been waiting there since Tuesday."),
("November 21, 2026","Virginia","Door in a hillside","Explained as an old root cellar.","Locked from the inside. The witness knocked. Somebody knocked back."),
("November 1, 2026","Montana","Missing time","Explained as the end of daylight saving time.","The witness lost four hours. Daylight saving time returned one of them."),
]
PARTY="".join(f"<option>{n}</option>" for n in ("1","2","3","4","5","6 or more"))
seen=[("light","Light with no identifiable source"),("sound","Sound that appeared aware of the observer"),("object","Object inconsistent with its surroundings"),("animal","Animal of irregular appearance or conduct"),("time","Discrepancy in elapsed time"),("trail","Trail or road that did not match the map"),("voice","Voice or telephone with no visible source"),("person","Person who was not present at the start of the visit"),("weather","Weather limited to a small area")]
page("report.html","Report a sighting | Department of Anomalous Affairs","Report an unusual sighting to the Department of Anomalous Affairs.",f'''
<section class="pagehead">
  <div class="wrap">
    <h1>Submit a report</h1>
    <p>{v("Members of the public may use this form to report an unusual observation. The Department will provide an explanation.","Witness intake form. The public response is shown in the public view. The Department’s assessment is shown here.")}</p>
    <p><a href="about.html#name">Why report unusual behavior to the Department?</a></p>
    <p class="meta">This form is part of the fiction. Nothing you choose is sent or saved.</p>
  </div>
</section>
<section>
  <div class="wrap office reportpage">
    <div class="office-main">
    <h2>Report an observation</h2>
    <form id="report" novalidate>
      <fieldset>
        <label>Location of observation<select name="place"><option>National park</option><option>Wildlife refuge</option><option>Desert or dry lakebed</option><option>Cave or mine</option><option>Trail or overlook</option><option>Shoreline or lighthouse</option><option>Open field</option><option>Location not shown on any map</option></select></label>
      </fieldset>
      <fieldset>
        <legend>Nature of observation (select all that apply)</legend>
        <p class="error" id="error" role="alert" hidden>Select at least one observation to continue.</p>
        {"".join(f'<label class="opt"><input type="checkbox" name="seen" value="{k}">{t}</label>' for k,t in seen)}
      </fieldset>
      <fieldset class="pair">
        <label>People in your party at the start<select name="before">{PARTY}</select></label>
        <label>People in your party at the end<select name="after">{PARTY}</select></label>
      </fieldset>
      <button class="button">Submit report</button>
    </form>
    <div id="result" class="panel" tabindex="-1" hidden>
      <h2>{v("Your report has been reviewed","Case opened")}</h2>
      <p>Case <strong id="case"></strong>, <span id="where"></span></p>
      <dl class="facts">
        <div><dt>Assigned to</dt><dd id="office"></dd></div>
        <div><dt>{v("Status","Priority")}</dt><dd id="priority"></dd></div>
      </dl>
      <ul class="plain" id="findings"></ul>
      <p>{v("No further action is required. The Department thanks you for visiting your public lands.","Contact the witness within one hour. Use the drainage explanation.")}</p>
    </div>
    </div>
    <div class="office-side">
      <div class="panel glance">
        <h2>What happens next</h2>
        <ol class="plain">
          <li>{v("Your report is given a case number.","The report is given a case number. The witness is given one as well.")}</li>
          <li>{v("Personnel compare it with earlier reports.","Personnel compare it with earlier reports, and with later ones where available.")}</li>
          <li>{v("An office is assigned.","An office is assigned. It is usually already on site.")}</li>
          <li>{v("You receive an explanation.","The witness receives an explanation and stops asking.")}</li>
        </ol>
      </div>
      <div class="panel">
        <h2>Before you report</h2>
        <ul class="plain">
          <li>{v("Move to a safe place.","Move away from the item. If it moves as well, stop.")}</li>
          <li>{v("Count the people in your party.","Count the party twice. Record both numbers.")}</li>
          <li>{v("Do not return to take a photograph.","Do not return to take a photograph. Several witnesses are already in it.")}</li>
        </ul>
      </div>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <h2>{v("Recent reports","Recent reports and actual findings")}</h2>
{rows([(f"<h3>{d}</h3><p class='meta'>{s}</p>",f"<p><strong>{t}.</strong> {v(p,i)}</p>") for d,s,t,p,i in RECENT])}
  </div>
</section>''')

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
import handbook
page("handbook.html","Employee handbook | Department of Anomalous Affairs","The employee handbook of the Department of Anomalous Affairs.",handbook.page(v))
import interagency
page("interagency.html","Interagency letters | Department of Anomalous Affairs","Letters between the Department of Anomalous Affairs and other agencies.",interagency.page(v,r))
import annual
page("annual-report.html","Annual report, 2026 | Department of Anomalous Affairs","The 2026 annual report of the Department of Anomalous Affairs.",annual.page(v,max(int(n["no"][5:]) for n in N.NOTICES if n["no"].startswith("2026-"))))
import mappage
page("map.html","Closures map | Department of Anomalous Affairs","Map of closures and advisories.",mappage.body(v))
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
