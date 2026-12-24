from cases import title
import officetext as OT,re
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
    ("Leave before dusk",v("Uneven ground, loose rock and drop-offs are difficult to see in low light. Visitors should plan to be back at their vehicles at least 30 minutes before sunset. Closing times are posted at each entrance.","Added in 2003, after a party of fourteen walked to an overlook at dusk and came back as fifteen. All fifteen had tickets, and all fifteen were missed at home.")),
    ("Do not measure caves",v("Tape measures, laser devices and measuring apps can disturb roosting bats. They are not permitted in any cave managed by the Department. Depths are listed on posted signs where available.","Added in 1974. The cave had grown a little for each measurement. The last person to take one is still on the other end of the line.")),
    ("Do not pick up items",v("Objects found on public land may be of historical interest and should be left where they are. Visitors are asked to note the location and <a href=\"report.html\">submit a report</a>.","Added in 1988, after a ranger lifted a compass and the needle turned to face the ranger. The ranger now runs this office.")),
    ("Stay on marked trails",v("Marked trails are inspected regularly and kept clear of hazards. Unmarked paths may be unstable, may cross private land and are not shown on visitor maps.","Added in 1953. The other trails are not ours. They are well kept, pleasantly shaded and not always there on the way back.")),
  ])+table(v("Areas maintained by this office","Sites guarded by this office"),[
    ("Harrow Basin",v("Wyoming. Closed through March 31, 2027, for scheduled trail maintenance. Crews are replacing fencing and signs along all access roads, and visitors nearby may hear low-level equipment noise.","Wyoming. The perimeter is 400 yards. Personnel wear ear protection, answer to numbers and leave anything with a name on it in the truck. The voice counts once a day, at 3:00 a.m. There are never any volunteers for that shift, and it is always full.")),
    ("Lantern Caves",v("New Mexico. The upper galleries are open for guided tours in summer, in groups of up to twelve. The lower level is closed all year to protect roosting bats, while crews continue to maintain the entrance gate, lighting and handrails.","New Mexico. Two people watch the line at all times, and it has not gone slack since 1974. They are asked not to pull on it. Once every few years, one of them does, very gently, and is pulled back just as gently.")),
    ("Cold Ferry",v("Alaska. The refuge is an important nesting area, and aircraft must remain above 2,000 feet. Crews maintain boundary markers and post seasonal notices for boaters and pilots.","Alaska. One observer watches the object from a hut with one window. A report is filed every day and has been identical since 1951. Observers may write their own, but none has found anything to change.")),
    ("Saint Orrin Overlook",v("Utah. Open daily, with a paved path, railings and parking for visitors. The overlook closes at 4:30 p.m. in winter because of reduced daylight, and crews count visitors at opening and closing time.","Utah. The railing faces the correct valley until sunset. After that, personnel face the parking lot and count. If a light appears across the river, they do not wave, although it has started waving first.")),
  ]),
  say2=v("If a gate is closed, please do not climb it. We would have to come and find you.","If you hear your own name, walk out of the basin and don’t answer. I was five years old at the time. I didn’t know there was a rule.")),
"recovery-and-collections":dict(
  bio=bio_section("About the Director",[
    v("Harold Pruitt was appointed Director in 1998, after a career caring for museum collections.","Harold Pruitt was appointed Director in 1998 and has been present every day since."),
    v("Director Pruitt is known for an excellent attendance record.","Director Pruitt was late once, in 1999. The inventory that morning was one item short. The item was found in the passenger seat of Pruitt’s car, with the seat belt fastened.")]),
  more=table("Storage requirements",[
    ("One item per room",v("Each object has a room of its own. This prevents accidental damage and allows temperature and light to be set for the needs of each object.","The first two items are now stored 900 miles apart. Each has turned to face the other. When one was moved six feet to the left, so was the other. The second room was empty at the time.")),
    ("Numbers, not names",v("Objects are referred to by catalog number in all records and conversations. This keeps the catalog consistent and avoids confusion between similar objects.","Items that are given names begin to answer to them. In 1994 a chair was called Gerald for a week. It took two years to stop.")),
    ("Daily inspection",v("Every object is inspected once a day, including weekends and holidays. Staff check its condition, the temperature of the room and the locks, and sign a log.","Confirms that every item is still there, and that there are no new ones. The log has a space for each item and one blank space at the end. Check the blank space first.")),
  ])+table("Selected holdings",[
    ("Brass compass",v("A pocket compass with a brass case, recovered in 1988 from a dry lakebed. It is in working order and shows light wear. Held as <a href=\"case-lakebed-compass.html\">lost property</a>.","Item 88-014. It does not point north. It is checked at 8:17 each evening and has given the same bearing since October 11, 2003. It must not be held, however much it seems to suggest it. Refer to the <a href=\"case-lakebed-compass.html\">case file</a>.")),
    ("Black umbrella",v("A full-length umbrella with a wooden handle, recovered in 1996. The fabric and frame are in good condition. No owner has been identified.","Always wet, for which the room has a drain. On the one day the umbrella was dry, the building flooded. It is now checked before the weather forecast.")),
    ("Framed photograph",v("A group portrait in a plain wooden frame, recovered in 1961. The people shown have not been identified, and the photographer is unknown. The glass has been replaced once.","Recovered in 1961. It shows the current staff of this office. Two people in it have not been hired yet, although one of them applied in October. The interview was described as a formality.")),
    ("Wall clock",v("An electric wall clock from a public building. It no longer keeps accurate time and has not been repaired, in order to preserve its original parts.","Keeps accurate time for somewhere else. It is not plugged in. Twice a year it changes by an hour, on dates that are not used in any country.")),
  ]),
  say2=v("Most of our collection is not on display. We hope you will take our word for it.","Kindly walk between storage rooms. Running encourages them, and it takes me the rest of the morning to settle everyone down.")),
"survey-and-mapping":dict(
  bio=bio_section(v("About the Acting Director","About the Director"),[
    v("Walter Bexley was appointed Acting Director in 1991 and is the longest-serving acting director in the Department’s history.","Edith Sorrel joined the Department as a junior surveyor. She led the Harrow Basin survey in 1962 and was chief surveyor by 1974. She has been on leave since May 10 of that year."),
    v("Under Acting Director Bexley, the office has maintained the Department’s historical survey records.","Walter Bexley carries out her duties and completes her performance review each year. The most recent one was returned with corrections.")]),
  more=table("Survey standards",[
    ("Measure once",v("Each distance is measured once, by a trained pair, using equipment that has been tested that week. This reduces cost, wear on equipment and disturbance to wildlife.","Some places change to fit the second answer. The first measurement is a question. The second is a suggestion.")),
    ("Work in pairs",v("Surveyors always work in pairs. Working in pairs is good safety practice and allows one person to record while the other measures.","Introduced on May 11, 1974, one day late. Pairs are tied together below ground, with a knot that is taught in the first week. Edith Sorrel invented it, and it has not been improved.")),
    ("Return all equipment",v("Equipment is signed out at the start of a survey and returned at the end. Shared equipment must be cleaned, checked and available to others by the following morning.","One line has been signed out since 1974 and is still in use. The equipment register considers it overdue and sends a reminder each May. In 2016 the reminder came back, initialed.")),
  ])+table("Map corrections",[
    ("Lantern Caves",v("The lower level is no longer shown on visitor maps because it is closed all year. The map now shows the upper galleries, the entrance and the parking area.","The lower level was removed. Any depth printed would be wrong by the time it was read. An early draft showed a staircase. There is no staircase, and crews have been asked not to look for it.")),
    ("Saint Orrin Overlook",v("The sunset viewpoint symbol has been removed because the overlook closes before dusk in winter. Parking and the paved path are still shown.","The river was removed, because it is there only after dark. The bridge was also removed. It had never been on any map, but visitors kept asking where it led.")),
    ("Harrow Basin",v("Markers from an earlier survey have been removed from the map to avoid confusion with trail signs. Access roads are shown as closed until further notice.","All six microphone positions were removed. Microphone 3 is now in storage, still recording. The basin is drawn slightly smaller than it is, to discourage interest.")),
  ]),
  say2=v("If the trail and the map disagree, please turn back and let us know.","Last week her pencil was a little shorter than it was the week before, so I have ordered more. One does like to be ready.")),
"public-information":dict(
  bio=bio_section("About the Director",[
    v("June Whitlock joined the Department as a records officer and was appointed Director in 2003.","June Whitlock identified the fifth name on tape 6 in 1988, while working as a records officer. The appointment as Director followed in 2003."),
    v("Director Whitlock oversees all public statements and the review of records for release.","Director Whitlock keeps a second telephone on the desk. It is not connected. It has rung seven times.")]),
  more=table(v("Terms used in notices","Approved explanations"),[
    ("Drainage",v("Water may collect in low areas after rain and make paths unsafe. Areas affected by drainage work are closed until the ground has dried, and visitors should use another route.","First choice since 2012. Suitable for any incident, including those indoors. It has been used at a site with no water, no slope and no ground, and there were no further questions.")),
    ("Trail maintenance",v("Personnel are repairing a path or its surroundings. This may include clearing trees, replacing signs or improving the surface, and longer projects are reviewed every year.","Suitable for long closures. The longest so far has lasted sixty-four years. When a visitor remarks on the length, agree with them and mention funding.")),
    ("Nesting birds",v("Birds in the area are nesting and should not be disturbed, for which reason nesting areas may be closed to walkers, boats and aircraft. Visitors should keep dogs on a leash nearby.","In use at Cold Ferry since 1951. No nests have been found there, and no birds either. Birdwatchers are sent to a different lake, which is excellent.")),
    ("Roosting bats",v("Bats rest in caves for much of the year and can be harmed by noise, light and movement. Caves may be closed for a season to protect them.","The current roosting season at Lantern Caves began in 1974. The actual bats left the same week. They have moved to a cave eleven miles away and appear to be happier.")),
    ("Weather balloon",v("A balloon used to measure temperature, pressure and wind. Weather balloons may appear bright or slow-moving, especially at sunset, and are often reported by visitors.","Used 212 times as of 2012. Do not use twice in the same town on the same day. An actual weather balloon was reported in 2015. It took six weeks to establish what it was.")),
  ]),
  say2=v("If an answer seems short, it is because there is nothing more to say.","She has started asking what day it is as well.")),
"visitor-services":dict(
  bio=bio_section("About the Director",[
    v("Ruth Calloway joined the Department in 2013 as a visitor assistant and later led visitor surveys at several sites. She becomes the first Director of Visitor Services in January 2027.","Ruth Calloway first came to a Department site in August 1996, when she was six. She was nine hours late for dinner. She joined in 2013. Under “previous experience”, she wrote: “I was walked out.”"),
    v("Director Calloway has said that she remembers what it is like to be lost, and that a friendly face makes all the difference.","Director Calloway ties her shoes with a knot that is only taught to surveyors. She has never been one. Asked who showed her, she says that it was a lady at work.")]),
  more=table(v("Services for visitors","What we offer"),[
    ("Waiting room",v("Seats, drinking water, maps and a telephone are available during opening hours. Families and groups are welcome.","A lamp, a clock and twelve chairs, one of which has a coat over it to show that it is taken. The coat is folded differently each morning.")),
    ("Trail maps",v("Free maps of all open areas are available in large print. Staff can suggest routes that suit the time and experience of each visitor.","Maps are free. Each is checked against the locked set before it is handed over. If a visitor asks about a path that is not shown, find out where they saw it before you say that it is not there.")),
    ("Lost property",v("Items are kept for one year. After that, usable clothing is given to charity and other items are recycled.","Items are kept for one year, and for as long as it takes. An umbrella is held for a man who has described it perfectly every March since 2011. He says that he will be losing it soon.")),
    ("Help for families",v("Staff can provide wristbands for children with space for a meeting point. Families should agree on a place to meet before they set out.","Children are asked what they saw before the adults are. They are better at it. A child who says that a lady was nice is believed.")),
  ])+table(v("People we stay in touch with","People we look after"),[
    ("Saint Orrin Overlook",v("Visitors who took part in a guided walk in 2003 are contacted each October for the annual survey. Participation is voluntary, and all of them have taken part every year.","Fifteen people, or fourteen and one more. All fifteen have birthdays, and all fifteen are sent a card.")),
    ("Bitter Fork Trail",v("Walkers who return later than planned receive a follow-up call to check that they reached home safely.","Forty walkers who are up to three days younger than their friends. They were told that they look well rested. They do.")),
    ("Returning personnel",v("Employees who come back after a long absence may ask for help with housing, records and training.","One hundred and sixteen, from 2023. Some still wake at the hour they left, and the counter is always staffed then. It is on the roster as filing.")),
  ]),
  say2=v("If you are not sure whether to ask for help, please ask. That is what we are here for.","I was told that a guide must have found me. I have met all the guides. If you meet a person who says that they were walked out, believe them, and ask how she was."),
  records='<li><a href="case-saint-orrin.html">Saint Orrin missing tour group</a><br><span class="meta">Annual visitor survey</span></li><li><a href="report.html">Submit a report</a></li><li><a href="about.html#questions">Frequently asked questions</a></li><li><a href="accessibility.html">Accessibility</a></li>'),
"facilities-and-grounds":dict(
  bio=bio_section("About the Director",[
    v("Owen Marsh is a trained locksmith and joined the Department in 2004. Before this appointment, Marsh was responsible for repairs at headquarters and at several field sites.","Owen Marsh joined the Department in 2004. On the first day there was a key on the hook with OWEN on the label. It does not fit any door in the building, so far."),
    v("Director Marsh has introduced weekly inspections and a single register for all keys.","Director Marsh tries the key in every new door. There have been nine. Marsh is in no hurry, and says that it would be a pity to find out on an ordinary day.")]),
  more=table(v("Building rules","Building rules, and what happened"),[
    ("Use the numbered stairs",v("Each staircase has a number at the top and bottom. Please use the one closest to your destination and keep to the right.","There are four staircases. If you are on one that is not numbered, turn around without running. If it has a very good handrail, hold on to it. It was put there for a reason.")),
    ("Keep exits clear",v("Boxes and furniture must not be left in corridors or in front of doors. Exits are checked every morning.","The rule applies to exits. It does not apply to doors that have a chair in front of them. Leave the chair where it is, because it is doing something.")),
    ("Turn off the lights",v("Lights should be switched off when a room is not in use. This saves energy and extends the life of the fittings.","Turn off the lights, except in the hallway, the Director’s office, the waiting room and at Lantern Caves. Those are for somebody.")),
    ("Report changes to rooms",v("Please tell the office before moving furniture between rooms or changing the use of a room, so that plans can be kept up to date.","Report any room that has changed. Include whether you changed it. Most people did not, and are relieved to be asked.")),
  ])+table(v("Buildings in our care","Buildings in our care, and what they are like"),[
    ("Headquarters",v("Offices, the archive and staff facilities on four floors. Built before 1947 and extended several times.","Four floors, unless you count from the outside. It is fond of the people who work late. Their rooms are always warm.")),
    ("Storage facilities",v("Secure, climate-controlled rooms for the collection. Repairs are carried out together with Recovery and Collections.","We repair the corridors. What is behind the doors belongs to Harold Pruitt. On cold nights the empty rooms are heated as well, at the request of the items next door.")),
    ("Site huts",v("Small buildings at field sites, with a stove, seating and a radio. Each is inspected twice a year.","One stove, one lamp, one kettle and as many chairs as it takes. The hut at Cold Ferry was rebuilt in 1986 with a new floor. By the next morning, the old squeak was back in the same place.")),
  ]),
  say2=v("Please report small faults early. They are much easier to repair than large ones.","Find a room with your name on it that you haven’t been given yet? Close the door quiet, and act surprised later."),
  records='<li><a href="handbook.html#shared-spaces">Handbook: shared spaces</a></li><li><a href="interagency.html#new-york">Letter about a door, 2012</a></li><li><a href="records.html">Reading Room</a></li>'),
}
def director(v):
    """Extra sections shown only on the Office of the Director page."""
    bio=[v("Constance Amory was appointed Director in 2014, following a career in federal land management and records administration. She is the fourth person to lead the Department.","Constance Amory was appointed Director in 2014. On her first day, she requested every file on Edith Sorrel. She returned all but one."),
      v("Under her direction, the Department has expanded the <a href=\"records.html\">Reading Room</a> and begun a review of its historical records, some of which date to 1947.","The archive has asked for the remaining file eleven times. Each time, she replies that she is still reading it. It was four pages long when she signed it out.")]
    priorities=[
      ("Visitor safety",v("The first priority is to complete scheduled maintenance at Harrow Basin and reopen the area when conditions allow. Crews at all sites will also receive updated safety training in the spring.","All offices will be staffed on March 9. Leave will not be approved for that date. Personnel should know the location of the nearest exit and should not use it unless told to. See <a href=\"notices.html#n-2026-23\">alert 2026-23</a>.")),
      ("Historical records",v("The Department will continue its review of records from its first decades. Files that are no longer sensitive will be considered for release in the <a href=\"records.html\">Reading Room</a>.","Find out who has been adding to the historical records. The additions are accurate, well written and sometimes early. Do not discourage them.")),
      ("Accurate counts",v("Visitor counts will be improved at sites with limited daylight hours. Better counts help crews find overdue visitors quickly and plan staffing for busy periods.","Improve personnel counts. The total has been one too high since 1974. The purpose is no longer to correct it, but to find out where the extra one sits.")),
    ]
    past=[
      ("1947 to 1959",v("<strong>Warren Tolliver.</strong> Organized the Department, hired its first nine employees and opened its first three field sites. Also introduced the public notice system.","<strong>Warren Tolliver.</strong> Wrote the first rule: do not name anything. Retired after breaking it. The records do not say what was named, only that it came.")),
      ("1959 to 1971",v("Records for this period are being updated and will be added when the work is complete. Several of the Department’s current procedures date from these years.","The second director is not discussed. The portrait was taken down in 1971. The outline on the wall has been painted over nine times. The ninth coat was a different color, and so is the outline.")),
      ("1971 to 2014",v("<strong>Margaret Ostrander.</strong> The Department’s longest-serving Director. Introduced the case numbering system and visitor-count procedures, and opened the Reading Room.","<strong>Margaret Ostrander.</strong> Served for forty-three years. Her age was recorded as 58 at appointment and 58 at retirement. There was a cake with 58 candles, and she asked for no more.")),
      ("2014 to present",v("<strong>Constance Amory.</strong> Expanded the Reading Room, began the review of historical records and introduced annual reporting.","<strong>Constance Amory.</strong> Asked about the portrait once, was told, and has not asked again. She has since had the hallway lights replaced.")),
    ]
    return dict(
      bio=bio_section("About the Director",bio),
      more=table("Priorities for 2027",priorities)+table("Directors since 1947",past),
      say2=v("If you visited public land this year and noticed nothing unusual, we have done our job.","Do not submit it again. If it arrives again without being submitted, bring it to me unopened."),
      records='<li><a href="records.html">Reading Room</a></li><li><a href="handbook.html">Employee handbook</a></li><li><a href="notices.html">Notices</a></li><li><a href="records-requests.html">Records Requests</a></li>')
def data(v): return [
dict(slug="director",name="Office of the Director",est="1947",head="Constance Amory",title="Director of the Department",since=v("Appointed 2014","Appointed 2014. Fourth director. The second is not discussed."),staff=v("12 employees","12 employees, 3 of whom have met"),
 intro=v("The Office of the Director sets policy for the Department and coordinates the work of its six offices.","The Office of the Director decides what is secured, what is moved and what is never mentioned again."),
 say=v("The Department serves the public best when its work goes unnoticed. I am proud of how rarely our personnel are mentioned.","To all office directors: the Lantern Caves survey is to remain closed. I have read the request, and I have read who signed it. The answer is still no."),
 cases=[]),
dict(slug="field-operations",name="Field Operations",est="1947",head="Ray Dufresne",title="Director, Field Operations",since=v("Appointed 2009","Appointed 2009. Named in the Harrow Basin recording, 1962."),staff=v("118 employees","118 employees, counted twice daily"),
 intro=v("Field Operations maintains safe conditions on Department-managed land and carries out temporary closures.","Field Operations is first to arrive at every incident and last to leave. It secures the perimeter and controls who remembers seeing it."),
 say=v("Most of what we do is fences and signs. If you see one of ours, please take it seriously.","Every new hire asks me what tape 6 sounds like. Sounds like a fellow reading a list. You’ll be fine unless you’re on it."),
 cases=["cold-ferry","station-island","hollis-gap","tamsen-ridge","pell-harbor","section-40","marrow-swamp","lake-ansel","saint-orrin"]),
dict(slug="recovery-and-collections",name="Recovery and Collections",est="1952",head="Harold Pruitt",title="Director, Recovery and Collections",since=v("Appointed 1998","Appointed 1998. Has not taken leave. Does not say why."),staff=v("32 employees","32 employees. No two may hold the same key."),
 intro=v("Recovery and Collections preserves objects of historical interest found on federal land.","Recovery and Collections removes anomalous items from public land and keeps them away from the public, and from one another."),
 say=v("Every object has a story. Our role is to keep that story safe for future generations.","Drawer 14 is checked at 8:17 each evening. Record the bearing, and please do not record how it makes you feel, as we have enough of those."),
 cases=["lakebed-compass"]),
dict(slug="survey-and-mapping",name="Survey and Mapping",est="1947",head=v("Walter Bexley","Edith Sorrel"),title=v("Acting Director, Survey and Mapping","Director, Survey and Mapping"),since=v("Acting since 1991","On leave since May 10, 1974. The position is not to be filled."),staff=v("26 employees","26 employees, plus one"),
 intro=v("Survey and Mapping produces accurate and current maps of the nation’s public lands.","Survey and Mapping records places that do not stay the same size, and removes them from published maps."),
 say=v("A good map tells you where you are. We are committed to maps you can rely on.","I have only been minding the office, these thirty-five years. Edith’s desk is just as she left it, apart from the survey notes, which are updated from time to time. The handwriting is hers."),
 cases=["bitter-fork","harrow-basin","lantern-caves","quill-flat"]),
dict(slug="public-information",name="Public Information",est="1951",head="June Whitlock",title="Director, Public Information",since=v("Appointed 2003","Appointed 2003, eleven days before the Saint Orrin incident."),staff=v("16 employees","16 employees, all persuasive"),
 intro=v("Public Information responds to inquiries from visitors, the press and elected officials.","Public Information provides the public with explanations. It selects them for how quickly they end a conversation."),
 say=v("We welcome your questions and aim to answer every one as briefly as possible.","If a caller gives the name Edith, transfer the call to me at any hour. She will ask what year it is. Tell her the truth, and do not make it sound like bad news."),
 cases=["staff-guidance"]),
dict(slug="visitor-services",name="Visitor Services",est=v("2027. Opens January 4","2027. Overdue by about eighty years"),head="Ruth Calloway",title="Director, Visitor Services",since=v("From January 4, 2027","From January 4, 2027. A visitor since 1996."),staff=v("19 employees","19 employees. Every one of them was asked for by name."),
 intro=v("Visitor Services helps people to plan a visit, find lost property and get home safely.","Visitor Services looks after everyone who came back different, and keeps a chair for those who have not come back yet."),
 say=v("A good visit ends with everyone home in time for dinner. We are here to help with that part.","You’ll be tempted to tell people that nothing happened. Something did, and they know it. You don’t have to say what it was. You only have to stay in the room."),
 cases=[]),
dict(slug="facilities-and-grounds",name="Facilities and Grounds",est=v("2027. Opens January 4","2027. The door had been ready for some time"),head="Owen Marsh",title="Director, Facilities and Grounds",since=v("From January 4, 2027","From January 4, 2027. Holds one key that fits nothing, so far."),staff=v("12 employees","12 employees, all carrying chalk"),
 intro=v("Facilities and Grounds keeps the Department’s buildings safe, warm and in good repair.","Facilities and Grounds looks after a building that has its own ideas about how many rooms it needs."),
 say=v("If the lights work and the building is warm, you will never have to think about us, and that is how it should be.","Visitor Services has asked us to add its waiting room to the plans. Be glad to, once I find it. I’ve looked on all four floors, twice, with a flashlight. Please stop telling me it’s just past the stairs."),
 cases=[]),
]
def contents(h):
    """Gives every section heading an id made from its public title, and lists them for the On this page menu."""
    toc=[]
    def one(m):
        pub=re.sub(r'<span class="int">.*?</span>',"",m[1])
        i=re.sub(r"[^a-z]+","-",re.sub("<[^>]+>","",pub).lower()).strip("-")
        toc.append(f'<li><a href="#{i}">{m[1]}</a></li>'); return f'\n      <h2 id="{i}">{m[1]}</h2>'
    h=re.sub(r"(?:^|\n) {0,6}<h2>(.*?)</h2>",one,h)
    return h.strip(),"".join(toc)
def body(o,all_,cs,v,desc):
    x_=extras(v)[o["slug"]]
    t={c["slug"]:c for c in cs}
    cases="".join(f'<li><a href="case-{s}.html">{title(t[s],v)}</a><br><span class="meta">Case {t[s]["no"]}</span></li>' for s in o["cases"]) or '<li><a href="records.html">All records in the Reading Room</a></li>'
    cases=x_.get("records",cases)
    others="".join(f'<li><a href="office-{x["slug"]}.html">{x["name"]}</a><br><span class="meta">{desc[x["name"]]}</span></li>' for x in all_ if x is not o)
    # What visitors need comes first, and the background of the office comes last
    main=f'''{OT.about(o["slug"],v)}
      <div class="panel memo message">
        <h2>{v("Message from the Director","Internal memorandum")}</h2>
        <p>{o["say"]}</p><p>{x_["say2"]}</p>
        <p class="meta">{"Walter Bexley, Acting Director" if o["slug"]=="survey-and-mapping" else o["head"]+", Director"}</p>
      </div>
      <h2>{v("Responsibilities","Standing duties")}</h2>
      {OT.intro(o["slug"],v)}<ul class="rows">{OT.duties(o["slug"],v)}</ul>{OT.steps(o["slug"],v)}{x_["more"]}{OT.teams(o["slug"],v,o["staff"])}{x_["bio"]}
      <p>{v(*OT.TEXT[o["slug"]]["director"])}</p>{OT.history(o["slug"],v)}
      <h2>{"Records" if not o["cases"] else "Records held by this office"}</h2>
      <ul class="sidelist linkgrid">{cases}</ul>
      <h2>Other offices</h2>
      <ul class="sidelist linkgrid">{others}</ul>'''
    main,toc=contents(main)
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
  <div class="wrap office aboutpage annual officepage">
    <div class="panel glance">
      <h2>At a glance</h2>
      <dl class="facts">
        <div><dt>{o["title"]}</dt><dd>{o["head"]}</dd></div>
        <div><dt>Term of office</dt><dd>{o["since"]}</dd></div>
        <div><dt>Established</dt><dd>{o["est"]}</dd></div>
        <div><dt>Personnel</dt><dd>{o["staff"]}</dd></div>
      </dl>
    </div>
    <nav class="panel toc" aria-label="On this page">
      <h2>On this page</h2>
      <ul class="sidelist">{toc}</ul>
    </nav>
    <div class="office-main">
      {main}
    </div>
  </div>
</section>'''
