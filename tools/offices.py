def bio_section(title,paras):
    return f'''
      <h2>{title}</h2>
      {"".join(f"<p>{p}</p>" for p in paras)}'''
def table(title,rows):
    return f'''
      <h2>{title}</h2>
      <ul class="rows">{"".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a,b in rows)}</ul>'''
def extras(v):
    """Extra sections for each office page: biography, tables and a second paragraph for the message."""
    return {
"director":director(v),
"field-operations":dict(
  bio=bio_section("About the Director",[
    v("Ray Dufresne began as a park ranger and joined Field Operations in 1988. The appointment as Director followed in 2009.","Ray Dufresne was named in the Harrow Basin recording in 1962, at the age of five, and joined the Department in 1988 after finding Edith Sorrel’s compass."),
    v("Director Dufresne continues to inspect Department sites in person.","Director Dufresne has listened to tape 6 once. The voice pronounced the name correctly. New colleagues rarely do.")]),
  more=table(v("Rules for visitors","Rules for visitors, and why they were added"),[
    ("Leave before dusk",v("Uneven ground is difficult to see in low light.","Added in 2003, after a party of fourteen came back as fifteen.")),
    ("Do not measure caves",v("Equipment can disturb roosting bats.","Added in 1974. One person is still on the other end of the line.")),
    ("Do not pick up items",v("Objects on public land may be of historical interest.","Added in 1988, after a ranger lifted a compass and the needle turned to face the ranger.")),
    ("Stay on marked trails",v("Marked trails are inspected and maintained.","Added in 1953. The other trails are not ours, and they are not always there on the way back.")),
  ])+table(v("Areas maintained by this office","Sites guarded by this office"),[
    ("Harrow Basin",v("Fencing, signs and trail maintenance.","Perimeter at 400 yards. Personnel wear ear protection and answer to numbers.")),
    ("Lantern Caves",v("Entrance gate and visitor signs.","Two people watch the line at all times. It has not gone slack since 1974.")),
    ("Cold Ferry",v("Seasonal notices and boundary markers.","One observer. Reports are filed daily and have been identical since 1951.")),
    ("Saint Orrin Overlook",v("Parking area, path and railings.","The railing faces the correct valley until sunset. After that, personnel face the parking lot.")),
  ]),
  say2=v("If a gate is closed, please do not climb it. We would have to come and find you.","If you hear your own name, leave the basin and do not answer. I was five years old. Nobody had told me.")),
"recovery-and-collections":dict(
  bio=bio_section("About the Director",[
    v("Harold Pruitt was appointed Director in 1998, after a career caring for museum collections.","Harold Pruitt was appointed Director in 1998 and has been present every day since."),
    v("Director Pruitt is known for an excellent attendance record.","Director Pruitt was late once, in 1999. The inventory that morning was one item short. The item was found in the passenger seat of Pruitt’s car, with the seat belt fastened.")]),
  more=table("Storage requirements",[
    ("One item per room",v("Prevents accidental damage.","The first two items are now stored 900 miles apart. Each has turned to face the other.")),
    ("Numbers, not names",v("Keeps the catalog consistent.","Items that are given names begin to answer to them.")),
    ("Daily inspection",v("Confirms that each item is in good condition.","Confirms that every item is still there, and that there are no new ones.")),
  ])+table("Selected holdings",[
    ("Brass compass",v("Recovered in 1988. Held as <a href=\"case-lakebed-compass.html\">lost property</a>.","Item 88-014. Checked at 8:17 each evening. Refer to the <a href=\"case-lakebed-compass.html\">case file</a>.")),
    ("Black umbrella",v("Recovered in 1996. In good condition.","Always wet. On the one day it was dry, the building flooded.")),
    ("Framed photograph",v("A group portrait. The people shown have not been identified.","Recovered in 1961. It shows the current staff of this office. Two people in it have not been hired yet.")),
    ("Wall clock",v("No longer keeps accurate time.","Keeps accurate time for somewhere else.")),
  ]),
  say2=v("Most of our collection is not on display. We hope you will take our word for it.","Walk between storage rooms. Do not run. It encourages them.")),
"survey-and-mapping":dict(
  bio=bio_section(v("About the Acting Director","About the Director"),[
    v("Walter Bexley was appointed Acting Director in 1991 and is the longest-serving acting director in the Department’s history.","Edith Sorrel joined the Department as a junior surveyor. She led the Harrow Basin survey in 1962 and was chief surveyor by 1974. She has been on leave since May 10 of that year."),
    v("Under Acting Director Bexley, the office has maintained the Department’s historical survey records.","Walter Bexley carries out her duties and completes her performance review each year. The most recent one was returned with corrections.")]),
  more=table("Survey standards",[
    ("Measure once",v("Reduces cost and wear on equipment.","Some places change to fit the second answer.")),
    ("Work in pairs",v("Working in pairs is good safety practice.","Introduced on May 11, 1974.")),
    ("Return all equipment",v("Shared equipment must be available to others.","One line has been signed out since 1974. It is still in use.")),
  ])+table("Map corrections",[
    ("Lantern Caves",v("The lower level is no longer shown on visitor maps.","The lower level was removed. Any depth printed would be wrong by the time it was read.")),
    ("Saint Orrin Overlook",v("The sunset viewpoint symbol has been removed.","The river was removed. It is there only after dark.")),
    ("Harrow Basin",v("Markers from an earlier survey have been removed.","All six microphone positions were removed. Microphone 3 is now in storage. It is still recording.")),
  ]),
  say2=v("If the trail and the map disagree, please turn back and let us know.","Last week her pencil was shorter than it was the week before. I have ordered more.")),
"public-information":dict(
  bio=bio_section("About the Director",[
    v("June Whitlock joined the Department as a records officer and was appointed Director in 2003.","June Whitlock identified the fifth name on tape 6 in 1988, while working as a records officer. The appointment as Director followed in 2003."),
    v("Director Whitlock oversees all public statements and the review of records for release.","Director Whitlock keeps a second telephone on the desk. It is not connected. It has rung seven times.")]),
  more=table(v("Terms used in notices","Approved explanations"),[
    ("Drainage",v("Water may collect in low areas after rain. Please use another route.","First choice since 2012. Suitable for any incident, including those indoors.")),
    ("Trail maintenance",v("Personnel are repairing a path or its surroundings.","Suitable for long closures. The longest so far has lasted sixty-four years.")),
    ("Nesting birds",v("Birds in the area should not be disturbed.","In use at Cold Ferry since 1951. No nests have been found there.")),
    ("Roosting bats",v("Bats are resting and should not be disturbed.","The current roosting season at Lantern Caves began in 1974.")),
    ("Weather balloon",v("A balloon used to measure conditions in the air.","Used 212 times as of 2012. Do not use twice in the same town on the same day.")),
  ])+table(v("Services","Standing procedures"),[
    ("Visitor questions",v("Answered promptly and clearly. See the <a href=\"about.html#questions\">frequently asked questions</a>.","Answered before concern becomes curiosity.")),
    ("Press statements",v("Issued as soon as information has been confirmed.","Written before the incident where possible.")),
    ("Records requests",v("Reviewed in the order received. See <a href=\"records-requests.html\">Records Requests</a>.","Reviewed in the order received, including those received before the record exists.")),
  ]),
  say2=v("If an answer seems short, it is because there is nothing more to say.","She has started asking what day it is as well.")),
}
def director(v):
    """Extra sections shown only on the Office of the Director page."""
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
      bio=bio_section("About the Director",bio),
      more=table("Priorities for 2027",priorities)+table("Directors since 1947",past),
      say2=v("If you visited public land this year and noticed nothing unusual, we have done our job.","Do not submit it again. If it arrives again without being submitted, bring it to me unopened."),
      records='<li><a href="records.html">Reading Room</a></li><li><a href="handbook.html">Employee handbook</a></li><li><a href="notices.html">Notices</a></li><li><a href="records-requests.html">Records Requests</a></li>')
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
 cases=["cold-ferry","pell-harbor","section-40","saint-orrin"]),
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
    x_=extras(v)[o["slug"]]
    t={c["slug"]:c for c in cs}
    cases="".join(f'<li><a href="case-{s}.html">{t[s]["title"]}</a><br><span class="meta">Case {t[s]["no"]}</span></li>' for s in o["cases"]) or '<li><a href="records.html">All records in the Reading Room</a></li>'
    cases=x_.get("records",cases)
    others="".join(f'<li><a href="office-{x["slug"]}.html">{x["name"]}</a><br><span class="meta">{desc[x["name"]]}</span></li>' for x in all_ if x is not o)
    return f'''
<section class="pagehead casehead officehead">
  <div class="wrap">
    <div>
      <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li><a href="about.html">About the Department</a></li><li aria-current="page">{o["name"]}</li></ol></nav>
      <h1>{o["name"]}</h1>
      <p>{o["intro"]}</p>
    </div>
    <img src="assets/seal.webp" alt="" width="840" height="840">
  </div>
</section>
<section>
  <div class="wrap office">
    <div class="panel glance">
      <h2>At a glance</h2>
      <dl class="facts">
        <div><dt>{o["title"]}</dt><dd>{o["head"]}</dd></div>
        <div><dt>Term of office</dt><dd>{o["since"]}</dd></div>
        <div><dt>Established</dt><dd>{o["est"]}</dd></div>
        <div><dt>Personnel</dt><dd>{o["staff"]}</dd></div>
      </dl>
    </div>
    <div class="office-main">{x_["bio"]}
      <div class="panel memo message">
        <h2>{v("Message from the Director","Internal memorandum")}</h2>
        <p>{o["say"]}</p><p>{x_["say2"]}</p>
        <p class="meta">{"Walter Bexley, Acting Director" if o["slug"]=="survey-and-mapping" else o["head"]+", Director"}</p>
      </div>
      <h2>{v("Responsibilities","Standing duties")}</h2>
      <ul class="plain">{"".join(f"<li>{v(a,b)}</li>" for a,b in o["duties"])}</ul>{x_["more"]}
    </div>
    <div class="office-side">
      <div class="panel">
        <h2>{"Records" if not o["cases"] else "Records held by this office"}</h2>
        <ul class="sidelist">{cases}</ul>
      </div>
      <div class="panel">
        <h2>Other offices</h2>
        <ul class="sidelist">{others}</ul>
      </div>
    </div>
  </div>
</section>'''
