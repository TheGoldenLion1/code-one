"""Public notices, newest first. Add a new one at the top of the list and run build.py.
The three newest also appear on the home page."""
NOTICES=[
dict(no="2026-20",effective="December 22, 2026",ends=('No end date', 'No end date'),area=('Reading Room visitors', 'Reading Room visitors, and one caller'),approved=('J. Whitlock', 'Signature not on file'),
 date="December 22, 2026",kind="Information",office="Public Information",case="section-40",
 title=("Two records added to the Reading Room","Two records released"),
 pub="Records concerning Pell Harbor, Maine, and Section 40, Kansas, are now available in the Reading Room. Both matters were resolved at the time.",
 int="Neither matter was resolved. The Section 40 record was approved for release on December 21. Nobody in this office approved it. The signature is not one we have on file, but the second telephone rang as it was being checked."),
dict(no="2026-19",effective="December 18, 2026",ends=('March 31, 2027', 'To be determined by the site'),area=('All trails and access roads', '400 yards in every direction'),approved=('R. Dufresne', 'R. Dufresne, after some delay'),
 date="December 18, 2026",kind="Closure",office="Field Operations",case="harrow-basin",
 title=("Harrow Basin: closure extended","Harrow Basin: countdown in progress"),
 pub="Harrow Basin will remain closed through March 31, 2027, to allow scheduled trail maintenance to be completed. Visitors should plan alternative routes.",
 int="On December 14 at 3:00 a.m., the hum became speech. The voice is counting down by one number each day and began at 85. It will reach zero on March 9, 2027. No names have been read so far."),
dict(no="2026-17",effective="December 1, 2026",ends=('February 28, 2027', 'February 28, 2027, if there is still a sunset to avoid'),area=('Overlook, path and parking area', 'The overlook. The other valley is outside our authority'),approved=('R. Dufresne', 'R. Dufresne'),
 date="November 20, 2026",kind="Hours",office="Field Operations",case="saint-orrin",
 title=("Saint Orrin Overlook: winter hours","Saint Orrin Overlook: earlier onset"),
 pub="From December 1 through February 28, the overlook will close at 4:30 p.m. because of reduced daylight. Visitors must return to their vehicles before closing time.",
 int="The second valley now appears before sunset. Personnel report a single lit window on the far side of the river. Do not signal to it. It has begun to signal first."),
dict(no="2026-15",effective="October 14, 2026",ends=('Complete', 'When all fifteen can be told apart'),area=('Past visitors', 'Fifteen people. Fourteen were expected'),approved=('J. Whitlock', 'J. Whitlock'),
 date="October 14, 2026",kind="Information",office="Public Information",case="saint-orrin",
 title=("Annual visitor survey completed","Saint Orrin: annual check-in"),
 pub="The Department has completed its annual survey of past visitors to Saint Orrin Overlook. All participants reported a satisfactory experience. The Department thanks them for their time.",
 int="All fifteen members of the 2003 party were interviewed on October 11. Each was asked to tie a rope to a post. One used the knot E. Sorrel developed in 1958. The interviewer did not record which visitor it was, and cannot recall."),
dict(no="2026-11",effective="August 14, 2026",ends=('August 14, 2027', 'When the object leaves'),area=('Airspace below 2,000 feet', 'Airspace below 2,000 feet. The object is at 900'),approved=('R. Dufresne', 'R. Dufresne'),
 date="August 14, 2026",kind="Advisory",office="Field Operations",case="cold-ferry",
 title=("Cold Ferry Wildlife Refuge: flight restriction renewed","Cold Ferry: 75th year"),
 pub="The flight restriction over Cold Ferry Wildlife Refuge has been renewed for a further year to protect nesting birds. Aircraft must remain above 2,000 feet.",
 int="The object remains in place after 75 years. This morning, both of the 1951 cables were found coiled and tied in locked storage. They had been stored flat, in separate buildings."),
dict(no="2026-08",effective="June 15, 2026",ends=('September 7, 2026', 'September 7, 2026'),area=('Upper galleries', 'Upper galleries, for as long as they remain upper'),approved=('W. Bexley', 'W. Bexley. Countersigned by E. Sorrel'),
 date="June 5, 2026",kind="Information",office="Survey and Mapping",case="lantern-caves",
 title=("Lantern Caves: summer tours","Lantern Caves: measurement incident"),
 pub="Guided tours of the upper galleries begin on June 15. Groups are limited to twelve visitors. Tape measures and measuring devices are not permitted.",
 int="On May 30, a visitor aimed a measuring app at the closed shaft. The lower level deepened by four inches before the phone was taken away. The app’s last reading included a second figure, standing at the bottom."),
dict(no="2026-04",effective="March 10, 2026",ends=('Replaced by notice 2026-19', 'Replaced by alert 2026-19'),area=('Harrow Basin', 'Harrow Basin, and anyone named there'),approved=('R. Dufresne', 'R. Dufresne'),
 date="March 10, 2026",kind="Closure",office="Field Operations",case="harrow-basin",
 title=("Harrow Basin: temporary closure","Harrow Basin: hum has resumed"),
 pub="Harrow Basin is closed until further notice for trail maintenance. Visitors may hear low-level equipment noise from nearby roads.",
 int="The hum resumed on March 9 at 3:00 a.m., the same hour the 1962 recording ended. Director Dufresne has asked to be told first if any names are heard, and has asked not to be told if one of them is his."),
]
same=lambda v,x:x[0] if x[0]==x[1] else v(*x)
KINDS=[
("Closure","An area is closed or partly closed.","An area is contained."),
("Hours","Opening times have changed.","The site has changed when it happens."),
("Advisory","Visitors or pilots should take extra care.","Visitors or pilots have not taken enough care."),
("Information","General updates from the Department.","Something was noticed, and this came first."),
]
nid=lambda n:"n-"+n["no"]
def page(v):
    items="".join(f'''
      <li id="{nid(n)}">
        <div><p class="noticedate">{n["date"]}</p><p class="meta">Notice {n["no"]}<br>{n["kind"]}</p></div>
        <div><h2>{v(*n["title"])}</h2>
          <p>{v(n["pub"],n["int"])}</p>
          <dl class="facts">
            <div><dt>Effective</dt><dd>{n["effective"]}</dd></div>
            <div><dt>Ends</dt><dd>{same(v,n["ends"])}</dd></div>
            <div><dt>Area affected</dt><dd>{same(v,n["area"])}</dd></div>
            <div><dt>Approved by</dt><dd>{same(v,n["approved"])}</dd></div>
          </dl>
          <p class="meta">Issued by <a href="office-{n["office"].lower().replace(" ","-")}.html">{n["office"]}</a>. <a href="case-{n["case"]}.html">Related record</a></p></div>
      </li>''' for n in NOTICES)
    return f'''
<section class="pagehead">
  <div class="wrap">
    <h1>{v("Notices","Internal alerts")}</h1>
    <p>{v("The Department issues notices on closures, visitor hours and other matters of public interest. The most recent notice appears first.","The following alerts correspond to published notices of the same number. The published version must be used in all conversations with the public.")}</p>
  </div>
</section>
<section>
  <div class="wrap office">
    <div class="office-main">
    <ol class="rows notices">{items}
    </ol>
    </div>
    <div class="office-side">
      <div class="panel glance">
        <h2>Types of notice</h2>
        <dl>{"".join(f"<dt>{a}</dt><dd>{v(p,i)}</dd>" for a,p,i in KINDS)}</dl>
      </div>
      <div class="panel">
        <h2>Related pages</h2>
        <ul class="sidelist"><li><a href="map.html">Closures map</a></li><li><a href="records.html">Reading Room</a></li><li><a href="report.html">Submit a report</a></li></ul>
      </div>
    </div>
  </div>
</section>'''
def latest(v):
    items="".join(f'\n      <li><p class="noticedate">{n["date"]}</p><div><p><a href="notices.html#{nid(n)}">{v(*n["title"])}</a></p><p>{v(n["pub"],n["int"])}</p></div></li>' for n in NOTICES[:3])
    return f'''<section>
  <div class="wrap">
    <h2>{v("Latest notices","Latest alerts")}</h2>
    <ol class="rows">{items}
    </ol>
    <p><a href="notices.html">{v("View all notices","View all alerts")}</a></p>
  </div>
</section>
'''
