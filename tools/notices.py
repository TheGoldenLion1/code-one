"""Public notices, newest first. Add a new one at the top of the list and run build.py.
The three newest also appear on the home page."""
NOTICES=[
dict(no="2026-20",date="December 22, 2026",kind="Information",office="Public Information",case="section-40",
 title=("Two records added to the Reading Room","Two records released"),
 pub="Records concerning Pell Harbor, Maine, and Section 40, Kansas, are now available in the Reading Room. Both matters were resolved at the time.",
 int="Neither matter was resolved. The Section 40 record was approved for release on December 21. Nobody in this office approved it. The signature is not one we have on file, but the second telephone rang as it was being checked."),
dict(no="2026-19",date="December 18, 2026",kind="Closure",office="Field Operations",case="harrow-basin",
 title=("Harrow Basin: closure extended","Harrow Basin: countdown in progress"),
 pub="Harrow Basin will remain closed through March 31, 2027, to allow scheduled trail maintenance to be completed. Visitors should plan alternative routes.",
 int="On December 14 at 3:00 a.m., the hum became speech. The voice is counting down by one number each day and began at 85. It will reach zero on March 9, 2027. No names have been read so far."),
dict(no="2026-17",date="November 20, 2026",kind="Hours",office="Field Operations",case="saint-orrin",
 title=("Saint Orrin Overlook: winter hours","Saint Orrin Overlook: earlier onset"),
 pub="From December 1 through February 28, the overlook will close at 4:30 p.m. because of reduced daylight. Visitors must return to their vehicles before closing time.",
 int="The second valley now appears before sunset. Personnel report a single lit window on the far side of the river. Do not signal to it. It has begun to signal first."),
dict(no="2026-15",date="October 14, 2026",kind="Information",office="Public Information",case="saint-orrin",
 title=("Annual visitor survey completed","Saint Orrin: annual check-in"),
 pub="The Department has completed its annual survey of past visitors to Saint Orrin Overlook. All participants reported a satisfactory experience. The Department thanks them for their time.",
 int="All fifteen members of the 2003 party were interviewed on October 11. Each was asked to tie a rope to a post. One used the knot E. Sorrel developed in 1958. The interviewer did not record which visitor it was, and cannot recall."),
dict(no="2026-11",date="August 14, 2026",kind="Advisory",office="Field Operations",case="cold-ferry",
 title=("Cold Ferry Wildlife Refuge: flight restriction renewed","Cold Ferry: 75th year"),
 pub="The flight restriction over Cold Ferry Wildlife Refuge has been renewed for a further year to protect nesting birds. Aircraft must remain above 2,000 feet.",
 int="The object remains in place after 75 years. This morning, both of the 1951 cables were found coiled and tied in locked storage. They had been stored flat, in separate buildings."),
dict(no="2026-08",date="June 5, 2026",kind="Information",office="Survey and Mapping",case="lantern-caves",
 title=("Lantern Caves: summer tours","Lantern Caves: measurement incident"),
 pub="Guided tours of the upper galleries begin on June 15. Groups are limited to twelve visitors. Tape measures and measuring devices are not permitted.",
 int="On May 30, a visitor aimed a measuring app at the closed shaft. The lower level deepened by four inches before the phone was taken away. The app’s last reading included a second figure, standing at the bottom."),
dict(no="2026-04",date="March 10, 2026",kind="Closure",office="Field Operations",case="harrow-basin",
 title=("Harrow Basin: temporary closure","Harrow Basin: hum has resumed"),
 pub="Harrow Basin is closed until further notice for trail maintenance. Visitors may hear low-level equipment noise from nearby roads.",
 int="The hum resumed on March 9 at 3:00 a.m., the same hour the 1962 recording ended. Director Dufresne has asked to be told first if any names are heard, and has asked not to be told if one of them is his."),
]
nid=lambda n:"n-"+n["no"]
def page(v):
    items="".join(f'''
      <li id="{nid(n)}">
        <div><p class="noticedate">{n["date"]}</p><p class="meta">Notice {n["no"]}<br>{n["kind"]}</p></div>
        <div><h2>{v(*n["title"])}</h2>
          <p>{v(n["pub"],n["int"])}</p>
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
  <div class="wrap">
    <ol class="rows notices">{items}
    </ol>
  </div>
</section>'''
def latest(v):
    items="".join(f'\n      <li><p class="noticedate">{n["date"]}</p><p><a href="notices.html#{nid(n)}">{v(*n["title"])}</a></p></li>' for n in NOTICES[:3])
    return f'''<section>
  <div class="wrap">
    <h2>{v("Latest notices","Latest alerts")}</h2>
    <ol class="rows">{items}
    </ol>
    <p><a href="notices.html">{v("View all notices","View all alerts")}</a></p>
  </div>
</section>
'''
