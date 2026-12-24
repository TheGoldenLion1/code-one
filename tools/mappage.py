import json,os
G=json.load(open(os.path.dirname(__file__)+"/map.json"))
SH={"open":'<circle class="mark open" r="25"/>',"closed":'<path class="mark closed" d="M0-33L33 0L0 33L-33 0Z"/>',"active":'<rect class="mark active" x="-24" y="-24" width="48" height="48"/>',"watch":'<path class="mark watch" d="M0-34L34 26H-34Z"/>',"recovery":'<path class="mark recovery" d="M-15-28H15L30 0L15 28H-15L-30 0Z"/>'}
SITES=[("harrow","Harrow Basin","Wyoming","closed","active"),("lantern","Lantern Caves","New Mexico","closed","active"),("cold-ferry","Cold Ferry","Alaska","closed","active"),("saint-orrin","Saint Orrin","Utah","open","closed"),("lakebed","Dry lakebed","Nevada",None,"recovery"),
 ("pell-harbor","Pell Harbor","Maine","open","watch"),("station-island","Station Island","Michigan","open","watch"),("bitter-fork","Bitter Fork Trail","West Virginia","open","watch"),("marrow-swamp","Marrow Swamp","Georgia","open","watch"),("section-40","Section 40","Kansas","open","watch"),
 ("tamsen-ridge","Tamsen Ridge","Washington","open","watch"),("quill-flat","Quill Flat","Texas","open","watch"),("lake-ansel","Lake Ansel","Minnesota","open","watch"),("hollis-gap","Hollis Gap","Pennsylvania","open","watch")]
# There is no letter I, because it looks like the number 1. The next letter is K.
# Closures are numbered. Places under observation use letters, so the public map never shows a gap where Nevada is.
LABEL=lambda i:str(i) if i<6 else "ABCDEFGHJ"[i-6]
CLASSES=[
("Open","Visitors are welcome during posted hours. The area is inspected at least once a year, and only ordinary care is needed, as on any public land.","Nothing has happened here, or at least nothing that visitors have noticed. There are fewer of these every year."),
("Closed or limited","Some or all of the area is restricted for safety, maintenance or wildlife protection. The reason and the review date are given in <a href=\"notices.html\">Notices</a>.","The site is contained. What is here cannot be moved, so we stay. It is not expected to improve."),
("Under observation","","The site is harmless so far. It is left open, because a fence would make people curious. Personnel visit twice a year and compare notes with the previous visit."),
("Recovery site","","Something was found here and taken away, and the place is empty now. It is checked on the map and not in person."),
]
READ=[
("Symbols","A green circle marks an area that is open. A yellow diamond marks an area that is closed or limited. Each symbol also has a number or letter that matches the list of locations. The letter I is not used, because it can be mistaken for the number 1.","A square means that we are inside the fence. A triangle means that we are pretending to be on holiday. A diamond means that it depends on the time of day."),
("Position","Symbols show the general area and not the exact entrance. Visitors should follow the signs on the road and should not rely on this map for directions.","Symbols show where each site was when the map was drawn. This is close enough for all but one of them."),
("Boundaries","State lines are based on public census data. The boundaries of Department land are not shown because they are too small to see at this scale.","The boundaries are not shown. At this scale they would be too small to see, apart from Harrow Basin, which would be too large."),
("Updates","Survey and Mapping reviews this map whenever a notice is issued. The date of the last review is at the bottom of the page.","Survey and Mapping reviews this map whenever a notice is issued. Corrections should be sent in writing, with a grid reference."),
]
VISIT=[
("Check the notices","Conditions can change at short notice. Read the <a href=\"notices.html\">current notices</a> on the day you travel, and follow the signs when you arrive.","Conditions can change while they are being read. Read the <a href=\"notices.html\">current alerts</a> twice. If the second reading is different, do not go."),
("Use a current map","Older maps may not show recent changes to trails and roads. Printed maps are available at most visitor centers.","Older maps may show places that have asked to be left off. If a visitor has one, offer to replace it, and send us theirs."),
("Tell someone your route","Let someone know where you are going, how many people are with you and when you expect to return.","Let someone know how many of you there are. If they disagree when you get back, believe them."),
("Prepare for the conditions","Bring water, warm clothing and a light. Many of these areas are remote and have no staff on site.","Bring water, warm clothing and a light, and a chair if you are staying. Do not bring a tape measure."),
("Report anything unusual","Use the <a href=\"report.html\">report form</a>, and include the time and the nearest signpost if you can.","Direct visitors to the <a href=\"report.html\">report form</a> and thank them. Do not agree with them.")]
# Shown in the list under the map: public status, cleared status. The lakebed must stay cleared only.
STATUS={"harrow":("Closed","Contained"),"lantern":("Lower level closed","Contained"),"cold-ferry":("Closed to aircraft","Contained"),"saint-orrin":("Open in daylight","Restricted"),"lakebed":(None,"Recovery site"),"pell-harbor":("Open","Under observation"),"station-island":("Open after noon","Under observation"),"bitter-fork":("Open","Under observation"),"marrow-swamp":("Open","Under observation"),"section-40":("Open","Under observation"),"hollis-gap":("Open","Under observation"),"tamsen-ridge":("Open","Under observation"),"quill-flat":("Open","Under observation"),"lake-ansel":("Open, stay off the ice","Under observation")}
T=lambda s:20 if s=="watch" else 11
def body(v):
    table=lambda rows:"".join(f"<li><h3>{a}</h3><p>{v(p,i)}</p></li>" for a,p,i in rows)
    pins=""
    for i,(k,n,s,p,c) in enumerate(SITES,1):
        x,y=G["pts"][k]
        pub=f'<g class="pub">{SH[p]}<text class="on-{p}" y="{T(p)}">{LABEL(i)}</text></g>' if p else ""
        pins+=f'''
        <g class="map-pin{"" if p else " int"}" data-site="{k}" tabindex="0" role="button" aria-pressed="false" aria-label="{n}, {s}" transform="translate({x} {y})">
          <circle class="hit" r="54"/><circle class="ring" r="43"/>{pub}<g class="int">{SH[c]}<text class="on-{c}" y="{T(c)}">{LABEL(i)}</text></g>
        </g>'''
    key=lambda s,t:f'<li><svg viewBox="-36 -36 72 72" aria-hidden="true">{SH[s]}</svg>{t}</li>'
    mark=lambda s,i:f'<svg viewBox="-36 -36 72 72" aria-hidden="true">{SH[s]}<text class="on-{s}" y="{T(s)}">{LABEL(i)}</text></svg>'
    row=lambda i,k,n,s,p,c:f'''
          <li{"" if p else ' class="int"'}><button type="button" data-site="{k}" aria-pressed="false">{f'<span class="pub">{mark(p,i)}</span>' if p else ""}<span class="int">{mark(c,i)}</span><span><b>{n}</b> <span class="meta">{s}. {v(*STATUS[k]) if p else STATUS[k][1]}</span></span></button></li>'''
    group=lambda pub,cl,rng:f'''
        <div>
          <h2>{v(pub,cl)}</h2>
          <ul>{"".join(row(i,*x) for i,x in enumerate(SITES,1) if i in rng)}
          </ul>
        </div>'''
    a,b=G["pts"]["lakebed"],G["pts"]["saint-orrin"]
    return f'''
<section class="pagehead">
  <div class="wrap">
    <h1>{v("Closures and visitor map","Site map")}</h1>
    <p>{v("Select a location to view its current status, access and facilities. The map shows areas managed by the Department that are open, closed or subject to restrictions.","Select a site to view its containment status. This map shows everything the public map leaves out. It must not be removed from Department premises, or left alone with the other one.")}</p>
  </div>
</section>
<section>
  <div class="wrap map-wrap">
    <div>
      <svg class="map-svg" id="map" viewBox="0 0 975 610" role="group" aria-label="Map of the United States with Department locations">
        <path class="map-land" d="{G["land"]}"/>
        <path class="map-lines" d="{G["lines"]}"/>
        <path class="map-bearing int" d="M{a[0]} {a[1]}L{b[0]} {b[1]}"/>{pins}
      </svg>
      <ul class="map-legend pub">{key("open","Open")}{key("closed","Closed or limited")}</ul>
      <ul class="map-legend int">{key("closed","Restricted")}{key("active","Active containment")}{key("watch","Under observation")}{key("recovery","Recovery site")}</ul>
      <p class="meta int">Dashed line indicates the bearing of Item 88-014 since October 2003.</p>
      <div class="map-list" id="locations">{group("Closures and advisories","Under Department control",range(1,6))}{group("Open to visitors","Under observation",range(6,len(SITES)+1))}
      </div>
    </div>
    <div class="panel" id="map-panel" aria-live="polite">
      <p class="meta" id="map-state"></p>
      <h2 id="map-title"></h2>
      <p class="status" id="map-status"></p>
      <p id="map-desc"></p>
      <dl class="facts" id="map-facts"></dl>
      <p id="map-link"></p>
      <p><a href="#visit">{v("Directions, parking and what to bring","Directions, parking and what to expect")}</a></p>
      <p class="map-back"><a href="#map">Back to the map</a></p>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <h2 id="visit"><span id="visit-title"></span>: {v("visitor details","details for personnel")}</h2>
    <p>{v("Details change with the location selected above. Distances and times are approximate. Check the <a href=\"notices.html\">notices</a> before you travel.","Details change with the location selected above, and sometimes on their own. Distances are correct for the way in.")}</p>
    <ul class="rows" id="map-visit"></ul>
  </div>
</section>
<section>
  <div class="wrap">
    <h2>How areas are classified</h2>
    <ul class="rows">{"".join(f"<li{'' if p else ' class=int'}><h3>{a}</h3><p>{v(p,i) if p else i}</p></li>" for a,p,i in CLASSES)}</ul>
  </div>
</section>
<section>
  <div class="wrap">
    <h2>{v("How to read this map","How to read this map, and when to stop")}</h2>
    <ul class="rows">{table(READ)}</ul>
  </div>
</section>
<section>
  <div class="wrap">
    <h2>{v("Before you visit","Advice given to visitors")}</h2>
    <ul class="rows">{table(VISIT)}</ul>
  </div>
</section>'''
