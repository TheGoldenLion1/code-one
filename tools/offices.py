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
def body(o,all_,cs,v):
    t={c["slug"]:c for c in cs}
    cases="".join(f'<li><a href="case-{s}.html">{t[s]["title"]}</a><br><span class="meta">Case {t[s]["no"]}</span></li>' for s in o["cases"]) or '<li><a href="records.html">All records in the Reading Room</a></li>'
    others="".join(f'<li><a href="office-{x["slug"]}.html">{x["name"]}</a></li>' for x in all_ if x is not o)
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
</section>
<section>
  <div class="wrap two">
    <div>
      <h2>{v("Responsibilities","Standing duties")}</h2>
      <ul class="plain">{"".join(f"<li>{v(a,b)}</li>" for a,b in o["duties"])}</ul>
    </div>
    <div class="panel memo">
      <h2>{v("Message from the Director","Internal memorandum")}</h2>
      <p>{o["say"]}</p>
      <p class="meta">{"Walter Bexley, Acting Director" if o["slug"]=="survey-and-mapping" else o["head"]+", Director"}</p>
    </div>
  </div>
</section>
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
