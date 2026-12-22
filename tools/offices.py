def director(v):
    """Extra sections shown only on the Office of the Director page."""
    from_to=lambda rows:"".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a,b in rows)
    bio=[v("Constance Amory was appointed Director in 2014, following a career in federal land management and records administration. She is the fourth person to lead the Department.","Constance Amory was appointed Director in 2014. On her first day, she requested every file on Edith Sorrel. She returned all but one."),
      v("Under her direction, the Department has expanded the <a href=\"records.html\">Reading Room</a> and begun a review of its historical records, some of which date to 1947.","The archive has asked for the remaining file eleven times. Each time, she replies that she is still reading it. It was four pages long when she signed it out.")]
    priorities=[
      ("Visitor safety",v("Complete scheduled maintenance at Harrow Basin and reopen the area when conditions allow.","All offices will be staffed on March 9. Leave will not be approved for that date. See <a href=\"notices.html#n-2026-19\">alert 2026-19</a>.")),
      ("Historical records",v("Continue the review of records from the Department’s first decades.","Find out who has been adding to them.")),
      ("Accurate counts",v("Improve visitor counts at sites with limited daylight hours.","Improve personnel counts. The total has been one too high since 1974.")),
    ]
    past=[
      ("1947 to 1959",v("<strong>Warren Tolliver.</strong> Organized the Department and opened its first three field sites.","<strong>Warren Tolliver.</strong> Wrote the first rule: do not name anything. Retired after breaking it.")),
      ("1959 to 1971",v("Records for this period are being updated.","The second director is not discussed. The portrait was taken down in 1971. The outline on the wall has been painted over nine times.")),
      ("1971 to 2014",v("<strong>Margaret Ostrander.</strong> Introduced the case numbering system and visitor-count procedures.","<strong>Margaret Ostrander.</strong> Served for forty-three years. Her age was recorded as 58 at appointment and 58 at retirement.")),
      ("2014 to present",v("<strong>Constance Amory.</strong> Expanded the Reading Room.","<strong>Constance Amory.</strong> Asked about the portrait once.")),
    ]
    return dict(
      bio=f'''
<section>
  <div class="wrap">
    <h2>About the Director</h2>
    {"".join(f"<p>{p}</p>" for p in bio)}
  </div>
</section>''',
      more=f'''
<section>
  <div class="wrap">
    <h2>Priorities for 2027</h2>
    <ul class="rows">{from_to(priorities)}</ul>
  </div>
</section>
<section>
  <div class="wrap">
    <h2>Directors since 1947</h2>
    <ul class="rows">{from_to(past)}</ul>
  </div>
</section>''',
      say2=v("If you visited public land this year and noticed nothing unusual, we have done our job.","Do not submit it again. If it arrives again without being submitted, bring it to me unopened."),
      records='<li><a href="records.html">Reading Room</a></li><li><a href="notices.html">Notices</a></li><li><a href="records-requests.html">Records Requests</a></li>')
def data(v): return [
dict(slug="director",name="Office of the Director",est="1947",head="Constance Amory",title="Director of the Department",since=v("Appointed 2014","Appointed 2014. Fourth director. The second is not discussed."),staff=v("12 employees","12 employees, 3 of whom have met"),
 intro=v("The Office of the Director sets policy for the Department and coordinates the work of its four offices.","The Office of the Director decides what is secured, what is moved and what is never mentioned again."),
 duties=[("Sets Department policy and priorities.","Approves all containment orders."),("Coordinates activity among the four offices.","Ensures that no office knows everything the others know."),("Reports to the Secretary of the Interior.","Reports to the Secretary of the Interior in general terms.")],
 say=v("The Department serves the public best when its work goes unnoticed. I am proud of how rarely our personnel are mentioned.","To all office directors: the Lantern Caves survey is to remain closed. I have read the request. I have read who signed it. The answer is still no."),
 cases=[]),
dict(slug="field-operations",name="Field Operations",est="1947",head="Ray Dufresne",title="Director, Field Operations",since=v("Appointed 2009","Appointed 2009. Named in the Harrow Basin recording, 1962."),staff=v("140 employees","140 employees, counted twice daily"),
 intro=v("Field Operations maintains safe conditions on Department-managed land and carries out temporary closures.","Field Operations is first to arrive at every incident and last to leave. It secures the perimeter and controls who remembers seeing it."),
 duties=[("Maintains fencing, signage and access roads.","Establishes perimeters. Fencing faces inward."),("Carries out temporary and seasonal closures.","Selects a closure reason from the approved list."),("Assists visitors who have become lost.","Confirms that the correct number of visitors has been found.")],
 say=v("Most of what we do is fences and signs. If you see one of ours, please take it seriously.","New personnel ask me what tape 6 sounds like. It sounds like someone reading a list. You will be fine unless you are on it."),
 cases=["cold-ferry","saint-orrin"]),
dict(slug="recovery-and-collections",name="Recovery and Collections",est="1952",head="Harold Pruitt",title="Director, Recovery and Collections",since=v("Appointed 1998","Appointed 1998. Has not taken leave. Does not say why."),staff=v("38 employees","38 employees. No two may hold the same key."),
 intro=v("Recovery and Collections preserves objects of historical interest found on federal land.","Recovery and Collections removes anomalous items from public land and keeps them away from the public, and from one another."),
 duties=[("Catalogs and preserves recovered objects.","Assigns each item a number. Items must not be given names."),("Maintains secure, climate-controlled storage.","Maintains separate storage for each item. Climate is not the concern."),("Processes claims for lost property.","Interviews anyone who claims an item. No claim has been genuine.")],
 say=v("Every object has a story. Our role is to keep that story safe for future generations.","Drawer 14 is checked at 8:17 each evening. Record the bearing. Do not record how it makes you feel. We have enough of those."),
 cases=["lakebed-compass"]),
dict(slug="survey-and-mapping",name="Survey and Mapping",est="1947",head=v("Walter Bexley","Edith Sorrel"),title=v("Acting Director, Survey and Mapping","Director, Survey and Mapping"),since=v("Acting since 1991","On leave since May 10, 1974. The position is not to be filled."),staff=v("26 employees","26 employees, plus one"),
 intro=v("Survey and Mapping produces accurate and current maps of the nation’s public lands.","Survey and Mapping records places that do not stay the same size, and removes them from published maps."),
 duties=[("Conducts land surveys on federal property.","Conducts surveys only where measurement is known to be safe."),("Publishes maps for public use.","Publishes maps with the necessary omissions."),("Maintains historical survey records.","Maintains the duty roster. E. Sorrel is to remain on it.")],
 say=v("A good map tells you where you are. We are committed to maps you can rely on.","I have been acting director for thirty-five years. Edith’s desk is as she left it, except for the survey notes, which are updated from time to time. The handwriting is hers."),
 cases=["harrow-basin","lantern-caves"]),
dict(slug="public-information",name="Public Information",est="1951",head="June Whitlock",title="Director, Public Information",since=v("Appointed 2003","Appointed 2003, eleven days before the Saint Orrin incident."),staff=v("19 employees","19 employees, all persuasive"),
 intro=v("Public Information responds to inquiries from visitors, the press and elected officials.","Public Information provides the public with explanations. It selects them for how quickly they end a conversation."),
 duties=[("Answers questions about closures and visitor safety.","Answers questions until there are no further questions."),("Reviews records for public release.","Reviews records and removes the interesting parts."),("Prepares statements for the press.","Maintains a supply of weather balloon statements, dated in advance.")],
 say=v("We welcome your questions and aim to answer every one as briefly as possible.","If a caller gives the name Edith, transfer the call to me at any hour. She asks what year it is. Tell her the truth."),
 cases=["staff-guidance"]),
]
def body(o,all_,cs,v,desc):
    x_=director(v) if o["slug"]=="director" else None
    t={c["slug"]:c for c in cs}
    cases="".join(f'<li><a href="case-{s}.html">{t[s]["title"]}</a><br><span class="meta">Case {t[s]["no"]}</span></li>' for s in o["cases"]) or '<li><a href="records.html">All records in the Reading Room</a></li>'
    others="".join(f'<li><a href="office-{x["slug"]}.html">{x["name"]}</a></li>' for x in all_ if x is not o)
    if x_:
        cases=x_["records"]
        others="".join(f'<li><a href="office-{x["slug"]}.html">{x["name"]}</a><br><span class="meta">{desc[x["name"]]}</span></li>' for x in all_ if x is not o)
    return f'''
<section class="pagehead casehead">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li><a href="about.html">About the Department</a></li><li aria-current="page">{o["name"]}</li></ol></nav>
    <h1>{o["name"]}</h1>
    <p>{o["intro"]}</p>
  </div>
</section>
<section>
  <div class="wrap">
    <dl class="facts">
      <div><dt>{o["title"]}</dt><dd>{o["head"]}</dd></div>
      <div><dt>Term of office</dt><dd>{o["since"]}</dd></div>
      <div><dt>Established</dt><dd>{o["est"]}</dd></div>
      <div><dt>Personnel</dt><dd>{o["staff"]}</dd></div>
    </dl>
  </div>
</section>{x_["bio"] if x_ else ""}
<section>
  <div class="wrap two">
    <div>
      <h2>{v("Responsibilities","Standing duties")}</h2>
      <ul class="plain">{"".join(f"<li>{v(a,b)}</li>" for a,b in o["duties"])}</ul>
    </div>
    <div class="panel memo">
      <h2>{v("Message from the Director","Internal memorandum")}</h2>
      <p>{o["say"]}</p>{"<p>"+x_["say2"]+"</p>" if x_ else ""}
      <p class="meta">{"Walter Bexley, Acting Director" if o["slug"]=="survey-and-mapping" else o["head"]+", Director"}</p>
    </div>
  </div>
</section>{x_["more"] if x_ else ""}
<section>
  <div class="wrap two">
    <div>
      <h2>{"Records" if not o["cases"] else "Records held by this office"}</h2>
      <ul class="plain">{cases}</ul>
    </div>
    <div>
      <h2>Other offices</h2>
      <ul class="plain">{others}</ul>
    </div>
  </div>
</section>'''
