"""Text of the home page. Closure dates must match notices.py and the map in script.js."""
import casetext
# name, state, case file, status, description, facts (label, public, cleared)
CLOSURES=[
("Harrow Basin","Wyoming","harrow-basin",("Closed through March 31, 2027","Active containment. Awake since March 9."),
 "The basin and all access roads are closed for scheduled trail maintenance while crews replace fencing and signs around the full boundary. Visitors on nearby roads may notice temporary fencing and low-level equipment noise, especially at night.",
 "No equipment is present. The hum resumed on March 9 and became a voice on December 14. It is counting down by one each day and will reach zero on March 9, 2027. Maintain a distance of 400 yards, and leave your name in the truck.",
 [("What is closed","All trails and access roads","400 yards in every direction"),("What is open","Nearby trails outside the fence","Nothing that can hear you"),("Next review","March 2027","3:00 a.m., every day")]),
("Lantern Caves","New Mexico","lantern-caves",("Lower level closed","Active containment. One person unaccounted for."),
 "The lower level is closed to protect roosting bats, which are easily disturbed by light and noise. The upper galleries open each summer for guided tours in groups of up to twelve, on which tape measures and other measuring devices are not permitted.",
 "The lower level is now eleven feet deeper than recorded in the 1974 survey. No bats have been observed since that year, or before it. Two people watch Edith Sorrel’s line at all times. It has never gone slack.",
 [("What is closed","Lower level","Lower level. The gate is locked from our side"),("What is open","Upper galleries, on summer tours","Upper galleries, for as long as they remain upper"),("Next review","May 2027","When she comes up")]),
("Cold Ferry Wildlife Refuge","Alaska","cold-ferry",("Closed to aircraft below 2,000 feet","Active containment. Object still in place."),
 "Low-flying aircraft, including helicopters and drones, are prohibited all year to protect nesting birds. The refuge is open to visitors on foot and by boat, who should stay at least 100 yards from nesting areas.",
 "The object remains stationary at 900 feet, where it has been since 1951. Birds avoid it. One observer watches it from a hut, files the same report every day and says good night to it.",
 [("What is closed","Airspace below 2,000 feet","Airspace below 2,000 feet. The object is at 900"),("What is open","The refuge, on foot or by boat","The refuge. Do not look for a shadow"),("Next review","August 14, 2027","When it leaves")]),
("Saint Orrin Overlook","Utah","saint-orrin",("Open, daylight only","Restricted. Annual check-ins continue."),
 "The overlook is open from sunrise until dusk, as the ground is uneven and there is no lighting after sunset. During winter hours, the overlook closes at 4:30 p.m., and visitors should allow ten minutes to return to their vehicles.",
 "After sunset, the overlook faces a different valley. In 2003, fourteen people walked out to it and fifteen came back. Personnel must count their party before and after, face the parking lot and ignore the bell.",
 [("What is closed","The overlook after dusk","The overlook after dusk. It has started early this year"),("What is open","Path and overlook, in daylight","Path and overlook, facing the correct valley"),("Next review","February 28, 2027","October 11, with fifteen chairs")]),
]
# Places "under observation" in the cleared view. name, state, case file or None, public, cleared
OPEN=[
("Pell Harbor","Maine","pell-harbor","The grounds of a former lighthouse station, with a level harbor path about half a mile long. The foundation of the tower can be seen from the path, which is open all year from sunrise to sunset.","The lighthouse was taken down in 1938, and its light is still on. Boats may follow it. Visitors may walk on the foundation, but should not climb anything they find there."),
("Station Island","Michigan","station-island","A small island in Lake Superior with one trail and a picnic area. Boats may land after noon, and visitors should bring water and check the weather before crossing.","The island is not there between dawn and noon. Its one resident is friendly and has not mentioned it. Leave before dawn."),
("Bitter Fork Trail","West Virginia","bitter-fork","A well-marked forest trail of moderate difficulty with several stream crossings. Visitors should allow extra time for the return walk.","Four miles long on the way in and six on the way out. An inspector set out on October 20 and was back on October 22. It was a day trip."),
("Marrow Swamp","Georgia","marrow-swamp","Wetland with a raised boardwalk and good views of wading birds. Visitors must remain on the boardwalk at all times. The best time to visit is early in the morning, when birds are most active.","A new line of bare footprints appears each month, beginning in the middle of the swamp and leading out to the parking area. This month they were smaller."),
("Section 40","Kansas","section-40","One square mile of open grassland that is used for grazing. Visitors may cross on foot during daylight. Please close every gate, even if it was open when you arrived.","A telephone rings in an empty field, and is not to be answered. If it does not stop after twelve rings, be polite and tell her the date."),
("Tamsen Ridge","Washington","tamsen-ridge","A historic fire lookout above a temperate rainforest, reached by a trail of three miles. Visitors may walk up to the tower. Rain is likely in every season, so waterproof clothing is recommended.","The lookout has been empty since 1961. It radios in a weather report every evening at 6:00 p.m., and the report is for the next day. Tomorrow will be wet."),
("Quill Flat","Texas","quill-flat","Six square miles of level desert with wide views and a historic boundary marker. There is no shade, and each person should carry at least one gallon of water.","The marker was put back in the right place 31 times. It had never moved. The desert is on its way northeast, and has not said why."),
("Lake Ansel","Minnesota","lake-ansel","A quiet lake surrounded by pine forest, with a boat landing that is open all year. In winter, visitors must stay off the ice while warning signs are in place.","An ice fishing hut appears each winter, on ice that cannot hold it, with the stove lit. Stay on the shore. If you are invited in, say that you are on duty."),
]
PLAN=[
("Check for changes","Read the latest <a href=\"notices.html\">notices</a> before you travel. Hours and closures can change with the season, the weather and the needs of wildlife.","Read the <a href=\"notices.html\">alerts</a> before you travel. If your visit is already described in one, stay at home."),
("Follow posted signs","Signs and fences are there for your safety. Please stay on marked trails, and do not enter a closed area even if it appears to be empty.","The signs are not true, but they are correct. If an area appears to be empty, that is why it is closed."),
("Stay with your party","Agree on a meeting point and a time to return. Count your party when you arrive and again before you leave.","Count your party when you arrive and again before you leave. If the numbers do not match, do not try to correct them yourself."),
("Leave things where they are","Rocks, plants and old objects are protected on federal land, and should be left as you found them so that others can enjoy them.","Leave everything where it is. Some of it is being kept there, and some of it is keeping something else there."),
]
ABOUT=[
("The Department of Anomalous Affairs was established in 1947 with nine employees. It works within the U.S. Department of the Interior and manages areas of federal land that need more attention than a typical park or refuge. Some have unstable ground, protected wildlife or historical objects. Others are simply difficult to reach.",
 "The Department was established in 1947 with nine employees, after two things were found that could not be left where they were. It is part of the U.S. Department of the Interior because no one has ever asked a second question about a fence. It recovers what can be moved, guards what cannot, and conceals both."),
("Today it has 235 employees. Crews inspect sites, repair trails and fences, preserve objects and keep maps up to date, while other staff answer questions from the public and review every report that the Department receives.",
 "Today it has 235 employees, plus one. Most of their neighbors believe that they inspect culverts. Several of them do, and the culverts are in excellent condition."),
]
# name, slug, people (public, cleared), public, cleared
OFFICES=[
("Office of the Director","director",("12 people","12 people"),"Sets policy, approves closures and coordinates the work of the other offices. It also prepares the budget and keeps the Department’s official files.","Approves every containment order and decides what is never mentioned again. One file has been signed out since 2014."),
("Field Operations","field-operations",("118 people","118 people, counted twice daily"),"Inspects sites and maintains fences, signs, trails and access roads. It is the largest office, with crews in every region of the country.","Arrives first and stays. The longest assignment began in August 1951 and has been handed from one person to the next ever since."),
("Recovery and Collections","recovery-and-collections",("32 people","32 people"),"Collects, repairs and stores objects of historical interest found on federal land. Its storage rooms hold 419 objects, each inspected daily.","Removes what can be moved and stores each item in its own room, facing the wall. Three of the rooms lock from the inside."),
("Survey and Mapping","survey-and-mapping",("26 people","26 people, plus one"),"Measures land, checks boundaries and publishes maps for visitors. Its archive holds surveys dating to 1947.","Draws two maps of every place and publishes the first. The key to the second is kept on Edith Sorrel’s desk."),
("Public Information","public-information",("16 people","16 people, all persuasive"),"Answers questions, issues notices and reviews records for release. In 2026 it responded to 1,204 reports from the public.","Explains things until people stop asking. The second telephone on June Whitlock’s desk is not connected. It has rung seven times."),
("Visitor Services","visitor-services",("19 people","19 people, each asked for by name"),"Helps visitors before, during and after a visit by returning lost property, providing maps and carrying out visitor surveys. Opens January 4, 2027.","Looks after everyone who came back different. The waiting room is for people who have not come back yet."),
("Facilities and Grounds","facilities-and-grounds",("12 people","12 people, all carrying chalk"),"Looks after buildings, heating, keys and supplies at headquarters and at field sites. Opens January 4, 2027.","Looks after a building that has more rooms than it was given. The new ones arrive already painted."),
]
REPORTING=[
("Stop and keep your distance","Do not touch, move or name the item. Keep children and pets close to you.","Do not touch, move or name the item. If it already has a name, do not ask how you know it."),
("Leave the way you came","Walk back along the same route and remain on marked trails. Do not return to take a photograph.","Leave by the route you entered. If that route no longer exists, remain in place and wait for personnel."),
("Check your party","Make sure that everyone is with you, and note the time, the place and what you noticed first.","Count twice, and note the time. If it is 8:17 p.m., say so before anything else."),
("Submit a report","Use the Department’s <a href=\"report.html\">report form</a>. It takes about two minutes to complete. Most reports have an ordinary explanation, and every one receives an answer.","Submit a <a href=\"report.html\">report</a>. An ordinary explanation will be assigned. Please accept it, as it was chosen for you."),
]
READING=[
("case-saint-orrin.html","Saint Orrin missing tour group, 2003","A counting error at a scenic overlook, and the visitor safety rules that followed.","Fourteen people went out, and fifteen came back. None of them is lying."),
("case-lantern-caves.html","Lantern Caves depth measurements, 1974","A survey of the lower level, and the closure that has been renewed every year since.","Edith Sorrel went down for one last reading. Her line is still tight."),
("case-harrow-basin.html","Harrow Basin audio survey, 1962","Nine nights of recordings made to study the wind.","It was not the wind. It knew their names."),
("annual-report.html","Annual report, 2026","The year in figures, including staff, reports and spending.","The year in figures. None of them add up, and all of them are off by one."),
("handbook.html","Employee handbook","Rules for all personnel, with the year each was added.","The rules, and the years in which we learned them."),
]
def page(v,rows,latest,records):
    listing=lambda items,cls:f'<ul class="listing {cls}">'+"".join(f"<li>{a}{b}</li>" for a,b in items)+"</ul>"
    head=lambda n,s,extra="":f'<h3>{n}</h3><p class="meta">{s}</p>{extra}'
    def closure(c):
        n,s,slug,st,p,i,facts=c
        dl="".join(f"<div><dt>{a}</dt><dd>{v(b,d)}</dd></div>" for a,b,d in facts)
        return head(n,s),f'<p class="status{" open" if st[0].startswith("Open") else ""}">{v(*st)}</p><p>{v(p,i)}</p><dl class="facts closure">{dl}</dl><p><a href="case-{slug}.html">Read the {n} case file</a></p>'
    def open_(o):
        n,s,slug,p,i=o
        return head(n,s),f"<p>{v(p,i)}</p>"+(f'<p><a href="case-{slug}.html">Read the {n} case file</a></p>' if slug else "")
    R=lambda L,num=False:rows([(f"<h3>{f'{k}. ' if num else ''}{a}</h3>",f"<p>{v(p,i)}</p>") for k,(a,p,i) in enumerate(L,1)])
    # The greeting is hidden until script.js checks the date. The dates are in script.js
    return f'''
<div class="greeting" id="greeting" hidden>
  <div class="wrap"><p><strong>Happy holidays{v(" from the Department of Anomalous Affairs."," to everyone on duty, and to the one in pencil.")}</strong> {v("Offices are closed on December 25 and January 1.","The kettle is on at every site.")} <a href="notices.html#n-2026-24">{v("View holiday hours","See who is on duty")}</a></p></div>
</div>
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
      <div><dt>{v("Records released","Records made uninteresting")}</dt><dd>{records}</dd></div>
      <div><dt>{v("Requests answered in 2026","Requests denied in 2026")}</dt><dd>{v("164","163")}</dd></div>
    </dl>
  </div>
</section>
<div class="pub nudge simplified"><div class="wrap"><p>Some information on this page has been simplified for the public.</p><button type="button" class="clearlink">Cleared personnel may view the full version</button></div></div>
<div class="int"><div class="wrap">{casetext.countdown()}</div></div>
<section>
  <div class="wrap">
    <h2 id="department">About the Department</h2>
    <div class="lede">{"".join(f"<p>{v(p,i)}</p>" for p,i in ABOUT)}</div>
    <p><a href="about.html">Read about the Department</a></p>
{listing([(f'<h3><a href="office-{s}.html">{n}</a></h3><p class="meta">{v(*k)}</p>',f"<p>{v(p,i)}</p>") for n,s,k,p,i in OFFICES],"offices")}
  </div>
</section>
<section id="closures">
  <div class="wrap">
    <h2>{v("Current closures","Active containment sites")}</h2>
    <p>{v("The following areas are closed or subject to restricted access. Closures protect visitors, wildlife and the land itself. Each one is inspected regularly and reviewed at least once a year, and visitors must comply with all posted signs while it remains in effect.","The following sites are under Department control. A fifth is not listed here, because the public version of this page must not have a gap in it. Personnel must not read this section aloud on site.")}</p>
{rows([closure(c) for c in CLOSURES])}
    <p><a href="map.html">See these on a map</a></p>
  </div>
</section>
<section>
  <div class="wrap">
    <h2 id="open">{v("Open to visitors","Under observation")}</h2>
    <p>{v("These areas are open to the public. There is no entry fee, and no reservation is needed.","These places are open to the public because closing them would draw attention. Nothing at any of them has harmed anyone. Personnel visit in ordinary clothes.")}</p>
{listing([open_(o) for o in OPEN],"places")}
  </div>
</section>
{latest}<section>
  <div class="wrap">
    <h2 id="plan">{v("Before you visit","Before you go anywhere")}</h2>
{listing([(f"<h3>{a}</h3>",f"<p>{v(p,i)}</p>") for a,p,i in PLAN],"plan")}
  </div>
</section>
<section>
  <div class="wrap">
    <h2 id="reporting">Reporting an unusual discovery</h2>
    <p>{v("If you find something on public land that you cannot explain, you can help by leaving it alone and telling the Department. Follow these steps.","Members of the public often find things before we do. These are the instructions they are given, and the ones who follow them are usually fine.")}</p>
{R(REPORTING,True)}
    <p><a class="button" href="report.html">Submit a report</a></p>
  </div>
</section>
<section>
  <div class="wrap">
    <h2 id="reading">From the Reading Room</h2>
    <p>{v("The Department releases records to the public when they are no longer considered sensitive. These are some of the most frequently read.","The Department releases records to the public when they are no longer considered believable. These are the ones people read twice.")}</p>
{rows([(f'<h3><a href="{h}">{t}</a></h3>',f"<p>{v(p,i)}</p>") for h,t,p,i in READING])}
    <p><a href="records.html">Visit the Reading Room</a></p>
  </div>
</section>'''
