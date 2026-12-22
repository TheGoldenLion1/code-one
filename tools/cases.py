def T(x,y,t,a="start",c="currentColor",w=500): return f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}" font-weight="{w}">{t}</text>'
P=lambda s:f'<g class="pub">{s}</g>'
I=lambda s:f'<g class="int">{s}</g>'
def svg(label,body): return f'<svg viewBox="0 0 480 320" role="img" aria-label="{label}" fill="none" stroke-linecap="round" stroke-linejoin="round">{body}</svg>'
def L(d,c="currentColor",w=2,e=""): return f'<path d="{d}" stroke="{c}" stroke-width="{w}" {e}/>'
A="var(--accent)"; M="var(--muted)"; D='stroke-dasharray="6 7"'

cold=svg("Field sketch of an object above a refuge, with a height line marked 900 feet",
 L("M20 270 Q90 235 150 262 T300 258 T460 268")+L("M40 285H440",M,1)+L("M70 262V80M60 80H80M60 262H80",M)+T(88,176,"900 ft",c=M)
 +P(L("M280 128C240 100 246 48 280 48S320 100 280 128ZM280 128L274 138H286ZM280 138Q268 170 284 196T278 240")+T(340,92,"Balloon"))
 +I('<circle cx="280" cy="84" r="34" fill="#05080a" stroke="currentColor" stroke-width="2"/>'+T(330,90,"Sphere",c=A,w=700)+"".join(f'<ellipse cx="280" cy="{250-i*6}" rx="26" ry="7" stroke="{A}" stroke-width="2"/>' for i in range(4))+T(318,240,"Cable, returned",c=A)))
pts=[(110,90),(240,55),(375,95),(380,215),(240,262),(105,210)]
harrow=svg("Plan of the basin with six numbered microphones around it",
 "".join(f'<ellipse cx="240" cy="158" rx="{a}" ry="{b}" stroke="{M}" stroke-width="1.5"/>' for a,b in[(200,128),(150,92),(98,58),(46,26)])
 +"".join(f'<circle cx="{x}" cy="{y}" r="15" fill="var(--panel)" stroke="currentColor" stroke-width="2"/>'+T(x,y+6,i+1,"middle",w=700) for i,(x,y) in enumerate(pts))
 +P(T(240,164,"Wind","middle"))+I("".join(L(f"M240 158L{240+(x-240)*.78:.0f} {158+(y-158)*.78:.0f}",A,2,D) for x,y in pts)+T(240,310,"Same volume at all six","middle",A,700)))
lantern=svg("Cross-section of the caves with depth marks",
 L("M20 50H190Q200 100 178 140T190 212")+L("M460 50H262Q252 98 276 142T262 212")+L("M178 110Q120 96 70 118Q110 136 178 132",M)+T(40,92,"Upper galleries",c=M)
 +P(L("M190 212Q226 226 262 212")+T(290,218,"212 ft"))
 +I(L("M190 212V282Q226 298 262 282V212",A)+L("M190 212H262M190 248H262",A,2,D)+T(280,217,"Monday, 212 ft",c=A)+T(280,253,"Friday, 219 ft",c=A)+T(280,290,"Today, 230 ft",c=A,w=700)))
ticks="".join(L("M210 48V60",M,2,f'transform="rotate({a} 210 160)"') for a in range(0,360,15))
compass=svg("Drawing of a brass compass",
 '<circle cx="210" cy="160" r="124" stroke="currentColor" stroke-width="3"/><circle cx="210" cy="160" r="114" stroke="currentColor"/>'+ticks+T(210,84,"N","middle",w=700)
 +P('<rect x="150" y="120" width="120" height="80" fill="#111"/>'+T(345,166,"Withheld",c=M))
 +I(f'<path d="M210 160L200 148L300 226L222 172Z" fill="{A}"/><circle cx="210" cy="160" r="7" fill="currentColor"/>'+L("M306 231L372 280",A,2,D)+T(350,308,"Last holder","middle",A,700)))
def ppl(n,y,c="currentColor"): return "".join(f'<g transform="translate({28+i*30} {y})" fill="{c}"><circle r="7"/><path d="M-9 34V20Q-9 11 0 11T9 20V34Z"/></g>' for i in range(n))
orrin=svg("Count of the tour party leaving and returning",
 T(20,50,"8:15 p.m., leaving")+ppl(14,78)+T(20,180,"8:20 p.m., returning")
 +P(ppl(14,208)+'<rect x="434" y="196" width="28" height="50" fill="#111"/>')+I(ppl(15,208)+T(20,290,"Fifteen. All of them look right.",c=A,w=700)))
def bar(y,n,l): return T(20,y+18,l)+(f'<rect x="190" y="{y}" width="{n*5}" height="24" fill="{A}"/>' if n else "")+T(200+n*5,y+18,n,w=700)
chart=svg("Bar chart of follow-up questions per 100 callers for each explanation: weather balloon 17, bats 9, drainage 0",
 T(20,40,"Follow-up questions per 100 callers",c=M)+P('<rect x="20" y="72" width="110" height="24" fill="#111"/><rect x="190" y="72" width="205" height="24" fill="#111"/>')+I(bar(72,41,"Swamp gas"))+bar(126,17,"Weather balloon")+bar(180,9,"Bats")+bar(234,0,"Drainage"))

# slug, record id, title, case no, place, opened, status(pub,int), intro(pub,int), svg, caption(pub,int), public story, finding, timeline, people, note, related
def cases(v,r): return [
dict(slug="cold-ferry",rid="r-51",title="The Cold Ferry object",no="DOA-51-003",place="Cold Ferry Wildlife Refuge, Alaska",date="August 14, 1951",
 status=v("Closed","Open. Object still in place."),
 intro=v("A survey crew reported an unidentified object above the refuge. The object was determined to be a weather balloon.","A dark metal sphere has remained stationary above the refuge since 1951. Attempts to lower it were unsuccessful. The cable was returned."),
 fig=cold,cap=v("Field sketch, redrawn for clarity.","Original field sketch by E. Sorrel."),
 told="A weather balloon drifted off course and was observed by a survey crew. Aircraft are prohibited from entering the area in order to protect nesting birds.",
 found="A solid metal sphere about 30 feet across. It casts no shadow, emits no heat and does not respond to wind. The Department is unable to lower it. Airspace restrictions are in place to prevent a collision.",
 time=[("06:40, August 14",f'Crew observes {r("a dark metal sphere")} at about 900 feet.'),("11:15, August 14",f'First cable attached. It {r("went slack, though nothing had let go")}.'),("05:50, August 15",f'Second cable attached overnight. Found at camp {r("neatly coiled and tied with a knot nobody recognized")}.'),("September 2","Refuge closed to aircraft.")],
 people=[("Edith Sorrel","Junior surveyor, Survey and Mapping"),("Thomas Akana","Field lead, Field Operations")],
 note="Added 1974, T. Akana: I have seen that knot since. Edith came up with it in 1958 and taught it to all of us. In 1951 she was as puzzled by it as I was.",
 rel=["harrow-basin","lantern-caves"]),
dict(slug="harrow-basin",rid="r-62",title="Harrow Basin audio survey",no="DOA-62-011",place="Harrow Basin, Wyoming",date="September 4, 1962",
 status=v("Closed","Reopened. Hum returned March 9."),
 intro=v("The Department conducted a nine-night acoustic survey of the basin to study wind conditions.","Six microphones recorded a single voice over nine nights. On the final night, the voice read out the names of the crew."),
 fig=harrow,cap=v("Microphone positions around the basin.","The voice reached every microphone at the same volume, near or far."),
 told="Wind passing through the basin produces a low tone that may resemble speech. The area is closed periodically for trail maintenance.",
 found="The voice has no identifiable source and does not diminish with distance. It identified each member of the crew by name. It also identified an individual not yet employed by the Department.",
 time=[("Night 1",f'All six microphones record {r("the same voice, speaking too low to follow")}.'),("Night 4",f'Microphone 3 is switched off. It {r("keeps recording")}.'),("Night 9",f'The voice {r("reads out the four names of the survey crew, then a fifth")}.'),("The next morning","Survey ends early. Equipment recovered.")],
 people=[("Edith Sorrel","Survey lead, Survey and Mapping"),("Thomas Akana","Field lead, Field Operations"),("Two technicians","Names withheld at their own request")],
 note="Added 1988, J. Whitlock: The fifth name on tape 6 is Ray Dufresne. We could not place it in 1962. Ranger Dufresne would have been five years old.",
 rel=["lakebed-compass","cold-ferry"]),
dict(slug="lantern-caves",rid="r-74",title="Lantern Caves depth measurements",no="DOA-74-006",place="Lantern Caves, New Mexico",date="May 6, 1974",
 status=v("Closed","Open. One person unaccounted for."),
 intro=v("A routine survey of the lower level was discontinued because of inconsistent readings.","The lower level increases in depth when measured. The survey was discontinued one day too late."),
 fig=lantern,cap=v("Cross-section, not to scale.","Cross-section with every reading, including the one nobody admits to taking."),
 told="Inconsistent results were attributed to measurement error. The lower level is closed during the bat roosting season.",
 found="The lower level deepened by seven feet in five days, and only while under measurement. Chief Surveyor Edith Sorrel descended alone to take a final reading. She did not return.",
 time=[("Monday","Lower level measured at 212 feet."),("Wednesday",f'Measured again at {r("216 feet, using the same line")}.'),("Friday",f'Measured at {r("219 feet")}. Survey called off.'),("Friday, 9:30 p.m.",f'{r("E. Sorrel signs out a line and her compass. Neither is signed back in.")}')],
 people=[("Edith Sorrel","Chief surveyor, Survey and Mapping"),("Thomas Akana","Deputy director, Field Operations")],
 note="T. Akana: We searched for eleven days. We did not take a tape measure. Her line was still tied at the top, and it was still tight.",
 rel=["lakebed-compass","cold-ferry"]),
dict(slug="lakebed-compass",rid="r-88",title="Item 88-014, found in a dry lakebed",no="DOA-88-014",place="Dry lakebed, Nevada",date="July 19, 1988",
 status=v("Closed","Contained. Checked daily."),
 intro=v("A ranger recovered a lost compass on federal land. No claim has been received.","The item is a compass that does not indicate north. It points to the last person to hold it. At the time of recovery, it was pointing to someone."),
 fig=compass,cap=v("Item 88-014. Part of this image is withheld.","Item 88-014. The needle follows the last person to hold it."),
 told="A brass compass was recovered on federal land and is held as lost property.",
 found="The item is the compass signed out by Edith Sorrel in 1974. Before Ranger Dufresne picked it up, the needle pointed southeast, toward Lantern Caves, and slightly down.",
 time=[("2:10 p.m., July 19",f'Ranger locates {r("a brass compass, warm, with the initials E.S.")} on the lakebed.'),("2:12 p.m., July 19",f'Ranger lifts the item. The needle {r("turns to point at the ranger")}.'),("July 22",f'Moved to {r("a lead-lined drawer, facing the wall")}.'),("August 1","Ranger’s transfer approved.")],
 people=[("Ray Dufresne","Ranger, reassigned to Field Operations"),("June Whitlock","Records officer, Public Information")],
 note="Drawer log, October 11, 2003, 8:17 p.m.: Needle moved for the first time in fifteen years. It now points to southern Utah. Nobody has touched it.",
 rel=["lantern-caves","saint-orrin"]),
dict(slug="saint-orrin",rid="r-03",title="Saint Orrin missing tour group",no="DOA-03-027",place="Saint Orrin Overlook, Utah",date="October 11, 2003",
 status=v("Closed","Open. Annual check-ins continue."),
 intro=v("A tour group was reported missing because of a ticketing error. All members of the party were accounted for.","Fourteen people walked to the overlook. Five minutes later, fifteen returned."),
 fig=orrin,cap=v("Party count from the ticket desk. Part of this image is withheld.","Party count from the ticket desk. We still do not know who to circle."),
 told="The size of the party was recorded incorrectly at the ticket desk. Visitors must leave the overlook by dusk because of uneven ground.",
 found="One additional person joined the party. All fifteen have families, official records and childhood photographs. The overlook faced a different valley during the five minutes in question.",
 time=[("8:15 p.m.","A party of fourteen walks to the overlook."),("8:17 p.m.",f'Desk clerk notes that {r("the lights in the valley are in the wrong place")}.'),("8:20 p.m.",f'The party returns with {r("fifteen people")}.'),("8:45 p.m.",f'Tickets collected. All are valid. One is {r("printed on paper last used in 1974")}.')],
 people=[("Ray Dufresne","Field lead, Field Operations"),("June Whitlock","Director, Public Information")],
 note="R. Dufresne: The old ticket was in the box with the rest and nobody saw who dropped it in. I asked the group if anyone knew knots. Fifteen people said no. One of them smiled.",
 rel=["lakebed-compass","staff-guidance"]),
dict(slug="staff-guidance",rid="r-12",title="Guidance on public inquiries",no="DOA-12-040",place="All offices",date="June 4, 2012",
 status=v("Current","In force"),
 intro=v("This guidance sets out how personnel should respond to inquiries from visitors and the press.","Since the events in New York, the public will accept nearly any explanation. Personnel must ensure that the public prefers not to ask for one."),
 fig=chart,cap=v("Results of a caller survey. One explanation has been retired.","Results of a caller survey. Swamp gas made people more curious."),
 told="Personnel should provide brief, clear answers and refer callers to published visitor information.",
 found="Interesting explanations invite further questions. Dull explanations end them. Of all explanations tested, only drainage produced no further questions.",
 time=[("May 2012","Calls to the Department triple after the events in New York."),("May 21",f'Five explanations tested on callers. {r("One caller asks to speak to the bison.")}'),("June 4",f'Guidance issued. {r("Swamp gas retired after 61 years of service.")}')],
 people=[("June Whitlock","Director, Public Information")],
 note="J. Whitlock: If a caller asks about a woman named Edith, do not use the drainage story. Take a number and put them through to me.",
 rel=["saint-orrin","cold-ferry"]),
]
PAPER={ # form, office, revised (public copy), revised (cleared copy)
"cold-ferry":("DOA Form 12, Incident","Field Operations","September 2, 1951","November 4, 1974"),
"harrow-basin":("DOA Form 20, Survey","Survey and Mapping","October 1, 1962","March 10, 2026"),
"lantern-caves":("DOA Form 20, Survey","Survey and Mapping","May 20, 1974","January 12, 2026"),
"lakebed-compass":("DOA Form 31, Recovery","Recovery and Collections","August 1, 1988","October 12, 2003"),
"saint-orrin":("DOA Form 12, Incident","Field Operations","October 13, 2003","October 11, 2025"),
"staff-guidance":("DOA Form 4, Guidance","Public Information","June 4, 2012","June 4, 2012"),
}
def render(c,v,all_):
    form,office,rp,ri=PAPER[c["slug"]]
    n=all_.index(c); step=lambda k,l:f'<a class="{l.lower()}" href="case-{all_[k]["slug"]}.html"><span>{l} case</span>{all_[k]["title"]}</a>'
    pager=(step(n-1,"Previous") if n else "")+(step(n+1,"Next") if n+1<len(all_) else "")
    t={x["slug"]:x for x in all_}
    return f'''
<section class="pagehead casehead">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li><a href="records.html">Reading Room</a></li><li aria-current="page">{c["no"]}</li></ol></nav>
    <h1>{c["title"]}</h1>
    <p>{c["intro"]}</p>
    <div class="marking"><p>{v("Approved for public release","Cleared personnel only")}</p><p>{v("Reviewed by the Office of Public Information. Distribution is unlimited.","Unauthorized disclosure is prohibited. Do not copy or remove from Department premises.")}</p></div>
  </div>
</section>
<section>
  <div class="wrap">
    <dl class="facts">
      <div><dt>Case number</dt><dd>{c["no"]}</dd></div>
      <div><dt>Location</dt><dd>{c["place"]}</dd></div>
      <div><dt>{"Issued" if c["slug"]=="staff-guidance" else "Opened"}</dt><dd>{c["date"]}</dd></div>
      <div><dt>Status</dt><dd class="status">{c["status"]}</dd></div>
      <div><dt>Responsible office</dt><dd><a href="office-{office.lower().replace(" ","-")}.html">{office}</a></dd></div>
      <div><dt>Last revised</dt><dd>{rp if rp==ri else v(rp,ri)}</dd></div>
    </dl>
  </div>
</section>
<section>
  <div class="wrap versions">
    <div class="told">
      <h2>{v("Summary of findings","Public explanation")}</h2>
      <p>{c["told"]}</p>
    </div>
    <div class="int found">
      <h2>Internal finding</h2>
      <p>{c["found"]}</p>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <h2>Timeline</h2>
    <ol class="rows timeline">
{chr(10).join(f'      <li><h3>{a}</h3><p>{b}</p></li>' for a,b in c["time"])}
    </ol>
  </div>
</section>
<section>
  <div class="wrap two">
    <div>
      <h2>Assigned personnel</h2>
      <dl>{"".join(f'<dt>{a}</dt><dd>{b}</dd>' for a,b in c["people"])}</dl>
    </div>
    <div>
      <div class="int panel memo"><h2>Note to file</h2><p>{c["note"]}</p></div>
      <h2>Related records</h2>
      <ul class="plain">{"".join(f'<li><a href="case-{s}.html">{t[s]["title"]}</a></li>' for s in c["rel"])}</ul>
    </div>
    <p class="formline">{form}. Case {c["no"]}. {v("Public copy. Pages 2 through 9 withheld.","Complete copy. Return to the {o} when finished.".replace("{o}",office+" office"))}</p>
    <p class="pub nudge"><button type="button" class="clearlink">Department personnel: view the complete copy</button></p>
    <nav class="pager" aria-label="Other cases">{pager}</nav>
  </div>
</section>'''
