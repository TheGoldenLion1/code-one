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
dict(slug="cold-ferry",rid="r-51",title="Cold Ferry weather balloon",cleared_title="The Cold Ferry object",no="DOA-51-003",place="Cold Ferry Wildlife Refuge, Alaska",date="August 14, 1951",
 status=v("Closed","Open. Object still in place."),
 intro=v("A survey crew reported an unidentified object above the refuge. The object was determined to be a weather balloon.","A dark metal sphere has remained stationary above the refuge since 1951. Attempts to lower it were unsuccessful. The cable was returned."),
 fig=cold,cap=v("Field sketch, redrawn for clarity.","Original field sketch by E. Sorrel."),
 told="A weather balloon drifted off course and was observed by a survey crew. Aircraft are prohibited from entering the area in order to protect nesting birds.",
 found="A solid metal sphere about 30 feet across. It casts no shadow, emits no heat and does not respond to wind. The Department is unable to lower it. Airspace restrictions are in place to prevent a collision.",
 time=[
("6:40 a.m., August 14",f'A four-person survey crew begins work at the north end of the refuge, where the junior surveyor observes {r("a dark metal sphere")} at about 900 feet, in a clear sky with no wind.'),
("8:15 a.m., August 14",f'The crew measures the object from three positions, and all three readings agree. It is noted that the object {r("casts no shadow, although the crew does")}.'),
("11:15 a.m., August 14",f'A cable is attached by aircraft and secured to a truck. Tension holds for four minutes, after which the cable {r("goes slack, though nothing has let go at either end")}.'),
("7:30 p.m., August 14",f'A second, heavier cable is attached and left in place overnight. Two crew members keep watch, and both report {r("falling asleep at the same moment")}.'),
("5:50 a.m., August 15",f'The second cable is found at camp, 2 miles from the object, {r("neatly coiled and tied with a knot nobody recognizes")}.'),
("August 20","Recovery efforts are suspended, and the crew is instructed to describe the object as a weather balloon."),
("September 2","The refuge is closed to aircraft below 2,000 feet, a restriction that is attributed to nesting birds and remains in effect."),
],
 people=[("Edith Sorrel","Junior surveyor, Survey and Mapping"),("Thomas Akana","Field lead, Field Operations")],
 note="Added 1974, T. Akana: I have seen that knot since. Edith came up with it in 1958 and taught it to all of us. In 1951 she was as puzzled by it as I was.",
 rel=["harrow-basin","lantern-caves"]),
dict(slug="bitter-fork",rid="r-53",title="Bitter Fork Trail inspection",no="DOA-53-006",place="Bitter Fork Trail, West Virginia",date="October 20, 1953",
 status=v("Closed","Open. Do not measure."),
 intro=v("Six inspectors who measured a forest trail recorded different results, which were found to have been caused by the equipment.","The trail is four miles long on the way in and six on the way out. Six inspectors walked it on the same morning and came back over three days."),
 fig="",cap="",
 told="Differences between the six results were attributed to worn measuring wheels.",
 found="The trail is longer on the way out. Time on it does not always match time in the parking area.",
 time=[
("October 20, 1953, 8:00 a.m.",f'Six inspectors set out ten minutes apart to measure the trail, and each one {r("walks alone and is asked to draw a map")}.'),
("October 20, 9:50 a.m.",f'The first inspector reaches the end of the trail after four miles and notes {r("a staircase among the trees. It has fourteen steps, an excellent handrail and nothing at the top")}.'),
("October 20, 12:00 noon",f'The first inspector returns on time and finds {r("the fifth inspector already in the parking area, and there since 8:30. The fifth inspector had set out at 8:40")}.'),
("October 20, 5:10 p.m.",f'The second inspector returns after {r("nine hours by our watches and four by the inspector’s own")}.'),
("October 22",f'The fourth inspector returns, {r("a day after the third, and apologizes for being a few minutes late")}.'),
("October 26",f'The six maps are compared. {r("No two of them show the same trail. One of them shows the inspectors")}.'),
("November 2","The findings are recorded as equipment error, and the trail is marked with signs and opened to visitors."),
],
 people=[("Edith Sorrel","Surveyor, Survey and Mapping"),("Five inspectors","Names withheld for privacy")],
 note="T. Hadley, November 2026: I read this file after I got back. The third inspector met a hiker who said good afternoon. That was in 1953. I believe that it was the same good afternoon.",
 rel=["station-island","saint-orrin"]),
dict(slug="station-island",rid="r-56",title="Station Island arrival times",no="DOA-56-014",place="Station Island, Michigan",date="June 11, 1956",
 status=v("Closed","Open. Present most afternoons."),
 intro=v("A survey crew had difficulty finding a small island in Lake Superior. The delay was attributed to morning fog, which is common in the area.","The island leaves at dawn and is back by noon. It has one resident, who makes tea."),
 fig="",cap="",
 told="Morning fog can hide the island completely. Boats are advised to land after noon.",
 found="The island is not there between dawn and noon. Anyone who is on it goes with it, and comes back.",
 time=[
("June 11, 1956, 10:20 a.m.",f'A four-person crew arrives to map the island and finds {r("open water, more than 400 feet deep")}.'),
("June 11, 12:00 noon",f'The fog clears, and the island is {r("where it should be. The water around it is perfectly calm")}.'),
("June 11, 12:25 p.m.",f'The crew lands and meets {r("the island’s only resident, who has already set out four cups")}.'),
("June 13, 4:50 a.m.",f'The crew watches from the boat. At first light the island {r("leaves. It does not sink. There is an island, and then there is a view of the far shore")}.'),
("June 14",f'One technician {r("falls asleep on the island and is on it when it goes. The technician returns with it at noon, rested, with sea salt on both boots")}.'),
("June 16",f'The Department considers closing the island. Records show {r("thirty-one overnight visitors since 1841. All of them came back, and most of them asked to go again")}. It is left open.'),
("June 18","The findings are recorded as fog, and landing hours are set for after noon, where they remain."),
],
 people=[("Thomas Akana","Field lead, Field Operations"),("Edith Sorrel","Surveyor, Survey and Mapping"),("Two technicians","Names withheld for privacy")],
 note="T. Akana: Edith asked why it was called Station Island when there was no station on it. The resident looked surprised and said: because it stops here.",
 rel=["pell-harbor","saint-orrin"]),
dict(slug="hollis-gap",rid="r-57",title="Hollis Gap waiting room",no="DOA-57-008",place="Hollis Gap Station, Pennsylvania",date="November 2, 1957",
 status=v("Closed","Open. The train is only delayed."),
 intro=v("A passenger seen at a closed railroad station was determined to have been using an out-of-date timetable.","The station closed in 1957. One passenger is still in the waiting room, with a valid ticket, for a train that was never on the timetable."),
 fig="",cap="",
 told="The passenger was attributed to an out-of-date timetable.",
 found="The timetable was correct. The passenger is waiting for a different train.",
 time=[
("November 2, 1957, 9:40 p.m.",f'The last train leaves Hollis Gap on time. The stationmaster goes to lock the waiting room and finds {r("one passenger still on the bench, who says that this was not their train. Theirs is the 9:55")}.'),
("November 2, 9:55 p.m.",f'The stationmaster checks the timetable, which {r("does not have a 9:55. Neither does any earlier one")}.'),
("November 3, 7:00 a.m.",f'Workers arrive to remove the furniture and find {r("the passenger in the same seat, with the same newspaper, asking whether there is any news. The workers decide not to take the bench")}.'),
("November 12",f'A retired conductor is asked to examine the ticket and reports that it {r("is genuine, and valid")}.'),
("November 14",f'The passenger is offered a seat on the evening bus and {r("thanks the crew, but would hate to miss the train")}.'),
("April 8, 1958",f'The rails are removed. {r("The passenger watches from the window and says how good it is to see the track being looked after")}.'),
("May 1, 1958","The findings are recorded as an out-of-date timetable, and the route is opened as a walking path."),
],
 people=[("One stationmaster","Name withheld for privacy"),("Two rangers","Names withheld for privacy")],
 note="R. Dufresne, 2013: I covered the evening shift for a week. I told the passenger that there hasn’t been a railroad here since before I started school. The passenger said that must be very hard on the people who work for it, and moved the suitcase so I could sit down.",
 rel=["station-island","bitter-fork"]),
dict(slug="tamsen-ridge",rid="r-61",title="Tamsen Ridge weather reports",no="DOA-61-011",place="Tamsen Ridge, Washington",date="October 3, 1961",
 status=v("Closed","Open. One report each evening."),
 intro=v("Weather reports received from a closed fire lookout were determined to be a delayed signal from another station.","The lookout has been empty since 1961. It radios in a weather report every evening, and the report is for the next day."),
 fig="",cap="",
 told="The reports were attributed to a delayed signal from another station.",
 found="The reports are made by a station that has no radio and no staff. They have not been wrong.",
 time=[
("September 30, 1961",f'The lookout closes for the last time. The radio is {r("unbolted from the desk and carried down the ridge on a mule")}.'),
("October 3, 6:00 p.m.",f'The dispatcher receives the evening weather report from Tamsen Ridge {r("as usual, and is halfway through writing it down before remembering")}.'),
("October 4",f'A ranger climbs to the lookout and finds {r("the door locked, the desk bare and a clean square in the dust where the radio used to be")}.'),
("October 5",f'The first two reports are compared with the weather. Each one {r("is correct, but for the day after it was sent")}.'),
("October 12, 6:00 p.m.",f'Two personnel spend the evening in the lookout. The report is received at the station {r("on time. The two in the lookout hear nothing, although one of them feels that it would be rude to sit in the chair")}.'),
("October 20",f'The dispatcher asks the lookout to identify itself. The reply is {r("Tamsen Ridge, go ahead")}.'),
("November 6","The findings are recorded as a delayed signal, and the case is closed."),
],
 people=[("One dispatcher","Name withheld for privacy"),("Two rangers","Names withheld for privacy")],
 note="R. Dufresne, 2011: Crews out there plan the week by it, one day at a time. I asked them if that bothered anybody. They said it’s better than the one on television.",
 rel=["pell-harbor","section-40"]),
dict(slug="harrow-basin",rid="r-62",title="Harrow Basin audio survey",no="DOA-62-011",place="Harrow Basin, Wyoming",date="September 4, 1962",
 status=v("Closed","Reopened. Hum returned March 9."),
 intro=v("The Department conducted a nine-night acoustic survey of the basin to study wind conditions.","Six microphones recorded a single voice over nine nights. On the final night, the voice read out the names of the crew."),
 fig=harrow,cap=v("Microphone positions around the basin.","The voice reached every microphone at the same volume, near or far."),
 told="Wind passing through the basin produces a low tone that may resemble speech. The area is closed periodically for trail maintenance.",
 found="The voice has no identifiable source and does not diminish with distance. It identified each member of the crew by name. It also identified an individual not yet employed by the Department.",
 time=[
("Night 1, September 4",f'Six microphones are placed around the basin, up to a mile apart, and all six record {r("the same voice, speaking too low to follow")}. The crew hears nothing in person.'),
("Night 3, September 6",f'The recordings are compared, and the sound is found to reach every microphone {r("at the same instant and the same volume")}. The crew tests the equipment and finds no fault.'),
("Night 4, September 7",f'Microphone 3 is switched off and disconnected as a test, and {r("continues to record")}.'),
("Night 7, September 10",f'The voice becomes clear enough to transcribe and is {r("counting down, one number each hour")}.'),
("Night 9, September 12",f'At 3:00 a.m., the voice {r("reads out the four names of the survey crew, then a fifth")}. It then stops, and the recording is labeled tape 6.'),
("September 13","The survey ends on schedule. The crew collects its equipment, and the findings are recorded as wind."),
("October 1",f'The basin is closed for trail maintenance, and a search of personnel records {r("finds no employee with the fifth name")}.'),
],
 people=[("Edith Sorrel","Survey lead, Survey and Mapping"),("Thomas Akana","Field lead, Field Operations"),("Two technicians","Names withheld at their own request")],
 note="Added 1988, J. Whitlock: The fifth name on tape 6 is Ray Dufresne. We could not place it in 1962. Ranger Dufresne would have been five years old.",
 rel=["lakebed-compass","cold-ferry"]),
dict(slug="pell-harbor",rid="r-67",title="Pell Harbor light sightings",no="DOA-67-019",place="Pell Harbor, Maine",date="November 2, 1967",
 status=v("Closed","Open. Light still in use."),
 intro=v("Fishing crews reported a light at a lighthouse station that had closed in 1938. It was determined to be a reflection from wet stone.","The lighthouse at Pell Harbor was taken down in 1938. Its light has not stopped."),
 fig="",cap="",
 told="Light from passing vessels can reflect from wet stone along the shore. The former station grounds are open to visitors all year.",
 found="The light shines each night from the height of the old lamp room, 90 feet above an empty foundation. It keeps the schedule used by the station before it closed. Ships that follow it arrive safely.",
 time=[
("1938","The station is closed and the tower is taken down, with most of the stone going to repair the harbor wall."),
("November 2, 1967",f'A fishing crew returning after dark reports {r("a working light where no tower stands")}.'),
("November 5",f'The light is timed from the shore and found to flash once every eight seconds, {r("the same pattern the station used until 1938")}.'),
("November 9, 9:00 p.m.",f'Two personnel stand on the foundation and see nothing overhead, while a crew watching from the water reports {r("three people in the lamp room")}.'),
("November 10, 6:15 a.m.",f'Personnel find {r("wet footprints on the foundation. They walk in a circle, as if on a staircase, and stop where the first step would have been")}.'),
("November 12",f'The Department considers removing the station from harbor charts but decides to leave it in place after records show that {r("eleven crews have followed the light home since 1938")}.'),
("November 20","The findings are recorded as a reflection, and the station grounds reopen to visitors."),
],
 people=[("Thomas Akana","Field lead, Field Operations"),("Edith Sorrel","Survey lead, Survey and Mapping")],
 note="T. Akana: Edith wanted to climb it. I told her there was nothing there to climb. She said that had not stopped the other one.",
 rel=["lantern-caves","cold-ferry"]),
dict(slug="lantern-caves",rid="r-74",title="Lantern Caves depth measurements",no="DOA-74-006",place="Lantern Caves, New Mexico",date="May 6, 1974",
 status=v("Closed","Open. One person unaccounted for."),
 intro=v("A routine survey of the lower level was discontinued because of inconsistent readings.","The lower level increases in depth when measured. The survey was discontinued one day too late."),
 fig=lantern,cap=v("Cross-section, not to scale.","Cross-section with every reading, including the one nobody admits to taking."),
 told="Inconsistent results were attributed to measurement error. The lower level is closed during the bat roosting season.",
 found="The lower level deepened by seven feet in five days, and only while under measurement. Chief Surveyor Edith Sorrel descended alone to take a final reading. She did not return.",
 time=[
("Monday, May 6","The survey team measures the lower level at 212 feet. The figure matches the previous survey, and work proceeds as planned."),
("Wednesday, May 8",f'A second measurement is taken to confirm the first. The result is {r("216 feet, using the same line")}. The line is checked against a steel tape and found to be accurate.'),
("Thursday, May 9",f'No measurements are taken. Markers placed on the cave floor {r("do not move. The depth changes only when someone measures it")}.'),
("Friday, May 10, 2:00 p.m.",f'A final measurement gives {r("219 feet")}. The survey is called off, and all personnel are ordered to the surface.'),
("Friday, May 10, 9:30 p.m.",f'{r("E. Sorrel signs out a line and her compass, giving the reason as one last reading. Neither is signed back in")}.'),
("Saturday, May 11",f'{r("Her line is found tied at the entrance. It is pulled tight and runs down out of sight")}. A search begins at 6:20 a.m.'),
("May 20","The lower level is closed for the bat roosting season. The closure has been renewed every year since."),
],
 people=[("Edith Sorrel","Chief surveyor, Survey and Mapping"),("Thomas Akana","Deputy director, Field Operations"),("Three surveyors","Names withheld for privacy"),("Two personnel, rotating","Daily site inspection, since 1974")],
 note="T. Akana: We searched for eleven days. We did not take a tape measure. Her line was still tied at the top, and it was still tight.",
 rel=["lakebed-compass","cold-ferry"]),
dict(slug="quill-flat",rid="r-77",title="Quill Flat boundary marker",no="DOA-77-012",place="Quill Flat, Texas",date="April 18, 1977",
 status=v("Closed","Open. Do not move the marker."),
 intro=v("A boundary marker that was repeatedly found out of position was determined to have been affected by loose, sandy soil.","Surveyors put the marker back in the right place 31 times. In 2025 they checked their work. The marker had never moved. The desert had."),
 fig="",cap="",
 told="The movement was attributed to settling of loose, sandy soil.",
 found="The marker stays where it is. The desert moves past it, about eleven feet at a time.",
 time=[
("April 18, 1977",f'A survey crew finds the marker {r("eleven feet from its recorded position. It is upright, and the ground around it has not been disturbed")}.'),
("April 19",f'The marker is dug out and {r("put back where it belongs. It weighs 340 pounds, and the crew mentions this more than once")}.'),
("October 4",f'The same crew returns and finds the marker {r("eleven feet out again, in the same direction")}.'),
("October 5",f'The marker is set in {r("four feet of concrete")}.'),
("March 14, 1978",f'The marker is found out of position {r("together with the concrete, which has no cracks in it")}.'),
("March 15",f'A camera is left at the site for one month. The photographs show {r("the marker, standing perfectly still. In the last week, a bush goes by")}.'),
("April 20, 1978","The findings are recorded as soil movement, a yearly check is introduced, and the case is closed."),
],
 people=[("Survey crew of three","Names withheld for privacy")],
 note="W. Bexley, 2025: I have written to all of the surveyors who are still living to say that the marker was right. One of them replied. The letter was one word long, and I shall not be filing it.",
 rel=["bitter-fork","tamsen-ridge"]),
dict(slug="section-40",rid="r-79",title="Section 40 ringing reports",no="DOA-79-004",place="Section 40, Kansas",date="March 3, 1979",
 status=v("Closed","Open. Do not answer."),
 intro=v("A ringing sound that was reported in an open field was traced to a damaged utility line.","A telephone rings in an empty field. There is no telephone. Somebody answered it."),
 fig="",cap="",
 told="A damaged utility line carried sound across open ground. The line has been repaired, and the land remains in use for grazing.",
 found="No telephone or utility line has ever been installed in Section 40. The ringing comes from a point about four feet above the ground. A person who stands there and says hello will be answered.",
 time=[
("7:40 a.m., March 3",f'An inspector checking fences hears {r("a telephone ringing in the middle of an empty field")}. It stops after twelve rings.'),
("March 5",f'The utility company is asked to check the area and reports {r("no line within nine miles")}.'),
("8:17 p.m., March 8",f'The ringing begins again, and a member of the field team {r("raises an empty hand and says hello. The ringing stops")}.'),
("8:18 p.m., March 8",f'{r("A woman asks how deep they are. The team member says they are at ground level. She thanks them and hangs up")}.'),
("March 9",f'The site is excavated to a depth of ten feet, and nothing is found. {r("The dial tone is louder at the bottom")}.'),
("March 12","The excavation is filled in, and a fence is placed around the area."),
("March 30","The findings are recorded as a utility line fault, and grazing resumes."),
],
 people=[("Carl Hensley","Field lead, Field Operations"),("One inspector","Name withheld. No longer uses a telephone.")],
 note="Added 2004, J. Whitlock: I have compared the 1979 recording with my own calls. It is the same woman. She does not sound any older.",
 rel=["lantern-caves","staff-guidance"]),
dict(slug="marrow-swamp",rid="r-84",title="Marrow Swamp footprints",no="DOA-84-009",place="Marrow Swamp, Georgia",date="March 1, 1984",
 status=v("Closed","Open. One set each month."),
 intro=v("Footprints found in the mud beside a boardwalk were determined to have been left by visitors who had stepped off the path.","Once a month, a person walks out of the middle of the swamp. Nobody has ever walked in."),
 fig="",cap="",
 told="The footprints were left by visitors who had stepped off the boardwalk.",
 found="The footprints lead out of the swamp and never into it. Each set belongs to a different person.",
 time=[
("March 1, 1984, 6:40 a.m.",f'A ranger opening the boardwalk finds {r("one line of bare footprints. It begins in the middle of the swamp, where the water is six feet deep")}.'),
("March 2",f'Casts are made of the clearest prints, which show {r("an adult, walking at an ordinary pace. There are no footprints leading in")}.'),
("March 9",f'A crew searches the area by boat and finds {r("no one, and no sign that there has been anyone. The bottom is undisturbed")}.'),
("April 1",f'A second line is found, which follows the same route and belongs to {r("a different person, who is taller and has a slight limp")}.'),
("May 1, 4:00 a.m.",f'Two personnel spend the night on the boardwalk, and both hear {r("a person walk past, close enough to touch. Both say good morning. One of them is answered")}.'),
("May 14",f'The Department considers closing the swamp. Records show that {r("nobody has been reported missing in the county, and nobody has been reported arriving")}. It is left open.'),
("June 4","The findings are recorded as visitors leaving the boardwalk, signs are added, and the case is closed."),
],
 people=[("Ranger on duty","Name withheld for privacy"),("Two personnel","Field Operations. Names withheld for privacy")],
 note="Ranger on duty, 1984: I followed them as far as the parking area, to make sure that they got out all right. It seemed like the least I could do.",
 rel=["pell-harbor","saint-orrin"]),
dict(slug="lakebed-compass",rid="r-88",title="Item 88-014, found in a dry lakebed",no="DOA-88-014",place="Dry lakebed, Nevada",date="July 19, 1988",
 status=v("Closed","Contained. Checked daily."),
 intro=v("A ranger recovered a lost compass on federal land, for which no claim has been received.","The item is a compass that does not indicate north. It points to the last person to hold it. At the time of recovery, it was pointing to someone."),
 fig=compass,cap=v("Item 88-014. Part of this image is withheld.","Item 88-014. The needle follows the last person to hold it."),
 told="A brass compass was recovered on federal land and is held as lost property.",
 found="The item is the compass signed out by Edith Sorrel in 1974. Before Ranger Dufresne picked it up, the needle pointed southeast, toward Lantern Caves, and slightly down.",
 time=[
("2:10 p.m., July 19",f'A ranger on routine patrol stops to clear litter from the lakebed and finds {r("a brass compass marked E.S., still warm")}. There are no footprints or tire tracks nearby.'),
("2:11 p.m., July 19",f'Before touching the item, the ranger notes that the needle {r("points southeast and slightly down, and is trembling")}.'),
("2:12 p.m., July 19",f'When the ranger lifts the item, the needle {r("turns to point at the ranger, and follows as the ranger walks around it")}.'),
("July 20",f'The item is logged as lost property and given the number 88-014. A records check {r("matches it to an item signed out at Lantern Caves in 1974")}.'),
("July 22",f'After two staff members report {r("the needle tapping against the glass at night")}, the item is moved to {r("a lead-lined drawer, facing the wall")}.'),
("August 1","The ranger’s request for transfer is approved, and the item is placed under daily inspection."),
],
 people=[("Ray Dufresne","Ranger, reassigned to Field Operations"),("June Whitlock","Records officer, Public Information")],
 note="Drawer log, October 11, 2003, 8:17 p.m.: Needle moved for the first time in fifteen years. It now points to southern Utah. Nobody has touched it.",
 rel=["lantern-caves","saint-orrin"]),
dict(slug="lake-ansel",rid="r-93",title="Lake Ansel ice hut",no="DOA-93-010",place="Lake Ansel, Minnesota",date="December 11, 1993",
 status=v("Closed","Open. Do not go out to it."),
 intro=v("An ice fishing hut seen on thin ice was determined to have been left there by its owner at the end of the previous season.","An ice fishing hut appears on the lake every winter with the stove already lit. The ice has never been thick enough to hold it."),
 fig="",cap="",
 told="The hut was left on the lake by an owner who has not been identified.",
 found="The hut is not brought onto the lake. It is there one morning, and it is always the same hut.",
 time=[
("December 11, 1993, 7:15 a.m.",f'A conservation officer reports a hut in the middle of the lake. The ice is {r("one inch thick, and had not been there the day before")}.'),
("December 11, 9:00 a.m.",f'A crew arrives and sees {r("smoke from the chimney and a light in the window. There are no tracks on the ice")}.'),
("December 11, 1:30 p.m.",f'The hut is studied through binoculars. On the table there is {r("a pot of coffee and a deck of cards, dealt for three. There are three people in the crew")}.'),
("December 12",f'A fourth person joins the crew. {r("The cards have been dealt for four")}.'),
("December 20",f'The hut is weighed by comparison with others of the same size, at about 600 pounds. The ice beneath it is {r("still one inch thick, and is not bending")}.'),
("March 28, 1994",f'The ice goes out overnight, and the hut {r("goes with it. Nothing is found on the bottom of the lake")}.'),
("April 15, 1994","The findings are recorded as an abandoned hut, warning signs are ordered, and the case is closed."),
],
 people=[("Crew of four","Names withheld for privacy")],
 note="R. Dufresne, 2016: New crew asked me what happens if one person goes to look on their own. I said the cards get dealt for two. They haven’t asked to go.",
 rel=["station-island","cold-ferry"]),
dict(slug="saint-orrin",rid="r-03",title="Saint Orrin missing tour group",no="DOA-03-027",place="Saint Orrin Overlook, Utah",date="October 11, 2003",
 status=v("Closed","Open. Annual check-ins continue."),
 intro=v("A tour group was reported missing because of a ticketing error. Following a full count, all members of the party were accounted for.","Fourteen people walked to the overlook. Five minutes later, fifteen returned."),
 fig=orrin,cap=v("Party count from the ticket desk. Part of this image is withheld.","Party count from the ticket desk. We still do not know who to circle."),
 told="The size of the party was recorded incorrectly at the ticket desk. Visitors must leave the overlook by dusk because of uneven ground.",
 found="One additional person joined the party. All fifteen have families, official records and childhood photographs. The overlook faced a different valley during the five minutes in question.",
 time=[
("7:50 p.m.","A tour party of fourteen checks in at the ticket desk, where each ticket is counted by hand and entered in the log."),
("8:15 p.m.","The party walks to the overlook, a distance of 300 feet, along a path with no other entrance or exit."),
("8:17 p.m.",f'The desk clerk looks out over the valley and notes that {r("the lights are in the wrong place, and that there is a river")}. The clerk loses sight of the party.'),
("8:20 p.m.",f'The party returns along the same path with {r("fifteen people")}. All appear calm, although several remark that {r("they were gone for most of the night")}.'),
("8:45 p.m.",f'Tickets are collected in a box at the exit, and all are found to be valid. One is {r("printed on paper last used in 1974")}.'),
("9:30 p.m.",f'Department personnel arrive and interview each visitor. {r("All fifteen know one another by name. All fifteen appear in photographs taken that morning")}.'),
("October 13","The incident is recorded as a ticketing error, and the overlook reopens with a requirement to leave by dusk."),
],
 people=[("Ray Dufresne","Field lead, Field Operations"),("June Whitlock","Director, Public Information")],
 note="R. Dufresne: The old ticket was in the box with the rest and nobody saw who dropped it in. I asked the group if anyone knew knots. Fifteen people said no. One of them smiled.",
 rel=["lakebed-compass","staff-guidance"]),
dict(slug="staff-guidance",rid="r-12",title="Guidance on public inquiries",no="DOA-12-040",place="All offices",date="June 4, 2012",
 status=v("Current","In force"),
 intro=v("This guidance sets out how personnel should respond to inquiries from visitors and the press.","Since the events in New York, the public will accept nearly any explanation. Personnel must ensure that the public prefers not to ask for one."),
 fig=chart,cap=v("Results of a caller survey. One explanation has been retired.","Results of a caller survey. Swamp gas made people more curious."),
 told="Personnel should provide brief, clear answers and refer callers to published visitor information.",
 found="Interesting explanations invite further questions. Dull explanations end them. Of all explanations tested, only drainage produced no further questions.",
 time=[
("May 7, 2012","Calls to the Department triple in the days after the events in New York, and many callers no longer accept standard explanations."),
("May 14",f'Public Information reviews every explanation issued since 1951. Records show that {r("weather balloons have been used 212 times, twice on the same day in the same town")}.'),
("May 21",f'Five explanations are tested on 500 callers. Personnel record how many follow-up questions each one receives. {r("One caller asks to speak to the bison")}.'),
("May 29",f'Results are reviewed. {r("Swamp gas")} produces the most questions. Drainage produces none, and several callers are found to end the conversation early.'),
("June 4",f'Guidance is issued to all offices. {r("Swamp gas is retired after 61 years of service")}. Personnel receive a one-page summary on drainage.'),
],
 people=[("June Whitlock","Director, Public Information")],
 note="J. Whitlock: If a caller asks about a woman named Edith, do not use the drainage story. Take a number and put them through to me.",
 rel=["saint-orrin","cold-ferry"]),
]
PAPER={ # form, office, revised (public copy), revised (cleared copy)
"cold-ferry":("DOA Form 12, Incident","Field Operations","September 2, 1951","August 14, 2026"),
"harrow-basin":("DOA Form 20, Survey","Survey and Mapping","October 1, 1962","December 18, 2026"),
"bitter-fork":("DOA Form 20, Survey","Survey and Mapping","November 2, 1953","December 23, 2026"),
"marrow-swamp":("DOA Form 12, Incident","Field Operations","June 4, 1984","December 23, 2026"),
"hollis-gap":("DOA Form 12, Incident","Field Operations","May 1, 1958","December 21, 2026"),
"tamsen-ridge":("DOA Form 12, Incident","Field Operations","November 6, 1961","December 24, 2026"),
"quill-flat":("DOA Form 20, Survey","Survey and Mapping","April 20, 1978","December 24, 2026"),
"lake-ansel":("DOA Form 12, Incident","Field Operations","April 15, 1994","December 24, 2026"),
"station-island":("DOA Form 12, Incident","Field Operations","June 18, 1956","December 23, 2026"),
"pell-harbor":("DOA Form 12, Incident","Field Operations","November 20, 1967","December 21, 2026"),
"section-40":("DOA Form 12, Incident","Field Operations","March 30, 1979","December 21, 2026"),
"lantern-caves":("DOA Form 20, Survey","Survey and Mapping","May 20, 1974","June 5, 2026"),
"lakebed-compass":("DOA Form 31, Recovery","Recovery and Collections","August 1, 1988","October 12, 2003"),
"saint-orrin":("DOA Form 12, Incident","Field Operations","October 13, 2003","October 14, 2026"),
"staff-guidance":("DOA Form 4, Guidance","Public Information","2014","2014"),
}
# Evidence listed in each case file: (item, public description, cleared description)
from hiddenfile import CLUES
EXHIBITS={
"cold-ferry":[
 ("Field sketch by E. Sorrel", "A one-page sketch, made on the morning of the sighting, which shows the object, the river and the position of the crew.", "A shadow was drawn under the object and then erased, although the mark can still be seen. It points toward the sun."),
 ("Steel cable, first attempt", "1,200 feet of standard cable, which was tested before use and returned to inventory after the survey.", "Stored flat since 1951. On August 14, 2026, it was found coiled and tied, in locked storage."),
 ("Steel cable, second attempt", "1,200 feet of heavy cable, which was also returned to inventory after the survey.", "Found the same way on the same morning, in a different building. The knots match, but they are neater than the first time."),
 ("Photographs, 12 prints", "Taken from the ground on August 14. Withheld because of poor image quality.", "Eleven show the object from the ground. The twelfth shows the crew, from above. All four are looking up, and one is waving."),
 ("Observers’ letters, 1952 to present", "Informal notes left by seasonal staff about the hut and local conditions.", "One from each observer to the next, all of them mentioning a chair. There are now more chairs than can be explained by the letters."),
],
"bitter-fork":[
 ("Inspectors’ maps, set of six", "Six hand-drawn maps made on October 20, which differ in small details and were used to prepare the visitor map.", "Each shows a different trail, and each is accurate. One is unsigned. It shows the trail from above, with all six inspectors in their correct places."),
 ("Measuring wheel", "Standard equipment, which was tested after the inspection and found to be worn.", "Tested after the inspection and found to be accurate. It reads four miles on the way in and six on the way out. It has been retired, and is turned to face the wall."),
 ("Enlarged copy of the map by E. Sorrel", "One of the six maps, clearly drawn, with notes on trail conditions.", "The only one of the six that shows both directions. Beside the return she wrote: longer because it is nicer. Take your time."),
 ("Parking area log, October 20 to 22", "Lists the arrival and departure of Department vehicles.", "The fifth inspector signs in at 8:30 and out at 8:40. Asked who had been standing in the parking area at the time, the inspector said: I did wonder."),
],
"station-island":[
 ("Lake charts, 1841 to 1955", "Six printed charts of the area, which show the island in slightly different positions.", "Four show the island in four places, and two show open water. All six are correct. None of them gives the time of day."),
 ("Card from the landing post", "A printed card listing boat times. Withheld because it is out of date.", "A timetable with twelve stops, of which we are the seventh. None of the other names is on any map. Beside the fifth, there is a note in blue ink: lovely, but bring a coat."),
 ("Teacup and saucer", "White china with a blue rim, taken in error in 1956 and kept in storage.", "It was meant to be returned, but at the next visit the crew was handed the matching spoon. The cup is warm every day at noon."),
 ("Pair of work boots", "Issued to a technician in 1956 and kept as an example of standard equipment.", "The salt on them is sea salt, and the nearest sea is more than 700 miles away. There is also sand in the left one. It is of a kind that is found on no beach we have asked."),
 ("Photograph from the boat", "One print, showing fog. Withheld because of poor image quality.", "Taken at 4:50 a.m. on June 13, as the island left. It is perfectly sharp. It shows the far shore, some birds and, on the water, the reflection of a house."),
],
"harrow-basin":[
 ("Tapes 1 through 5", "About sixty hours of recordings containing wind and equipment noise, stored in their original boxes.", "The same voice on every tape. Played together, all five are in time with one another."),
 ("Tape 6", "The recording from the final night. Withheld because the tape is damaged.", "The recording is not damaged. It must not be played in a closed room. The door should be open, and the listener should be sitting nearest to it."),
 ("Microphone 3", "A standard field microphone, which was switched off during the survey and returned to storage.", "Disconnected on September 7, 1962. Still recording. Storage staff have been asked not to say anything personal near it."),
 ("Crew list", "One typed page with four names. Withheld for privacy.", "Four names are typed, and a fifth was added by hand in 1988. The paper has room for more, and has been left that way."),
 ("Transcript of the countdown", "Withheld because of the condition of the recording.", "Forty-one numbers in 1962, spaced exactly one hour apart. A note in the margin says: it is being patient with us."),
],
"pell-harbor":[
 ("Harbor chart, 1936", "A printed chart showing the station two years before it closed, together with depths, rocks and shipping lanes.", "Still accurate, which is more than can be said for the later ones. Two rocks that moved in the storm of 1978 are shown where they are now."),
 ("Timing notes by E. Sorrel", "Two pages of measurements made from the shore with a stopwatch over two consecutive nights.", "One flash in every hundred is late. Beside this she wrote: like someone blinking. Then, underneath: or turning a page."),
 ("Plaster casts of footprints", "Casts made on the foundation in November 1967. Withheld, as they are not considered relevant to the findings.", "The boots match the pair issued to the last keeper, although they have been resoled at some point after 1938."),
 ("Station logbook", "The keepers’ daily record of weather and shipping from 1871 to 1938, now held by the town library.", "The last entry, dated the evening the station closed, says: staying on a while. The library reports that new pages have been added at the back."),
],
"lantern-caves":[
 ("Survey line, 300 feet","A standard braided line, purchased in 1972 and marked every ten feet, which was tested against a steel tape during the survey. Listed as in use.","All 300 feet are below ground, although the cave is 230 feet deep. The rest has not been accounted for, and there have been no offers to go and look."),
 ("Steel tape","Used on May 8 to check the survey line. It was tested before and after the survey and found to be accurate to within a quarter of an inch.","Tested and found to be accurate, which is the difficulty. It is kept in a locked case to remove the temptation."),
 ("Sign-out sheet, May 10","Lists the equipment issued on the final day of the survey. One entry has been withheld for privacy.","E. Sorrel, 9:30 p.m. One line, one compass. Expected return is written as: soon. The sheet has not been closed."),
 ("Field notebook","Forty pages of measurements and sketches made by the survey team, from which selected pages are held in the survey archive.","The last entry is in her handwriting. It reads: It is not getting deeper. It is making room."),
 ("Photographs, six prints","Taken at the cave entrance before the gate was installed, and used to plan the location of the fence.","Taken on the morning of May 11. The line is in all six. In the last one, the coat is gone."),
 ("Watch log, 1974 to present","A record of daily inspections at the entrance, in 52 volumes, noting the time, the weather and the names of the crew.","One entry an hour, with two sets of initials. Every entry says: tight. On some nights there are three sets of initials."),
],
"section-40":[
 ("Recording, 52 seconds", "Made by the field team on March 8. Withheld because of poor sound quality.", "A short conversation, then dripping water. When it is played near the second telephone, the telephone becomes warm."),
 ("Utility map", "Shows all known lines in the county and was provided by the utility company.", "Shows no lines in the area. The technician drew a small question mark in the middle of the field and dated it."),
 ("Soil samples, one per foot", "Ten samples of ordinary field soil, taken during the excavation.", "Nine are ordinary field soil. The tenth, which was tested in 2004, is limestone from a cave. It is from Lantern Caves."),
 ("Fence post", "Used to mark the location of the sound and removed after the excavation.", "When it was pulled up, the lower end was wet, and there was a pencil mark on it at ground level."),
],
"hollis-gap":[
 ("Railroad ticket","A one-way ticket for travel from Hollis Gap, issued in 1957.","A copy, made with permission. The original is in the band of the passenger’s hat. The destination is printed clearly. Everyone who reads it says that they went there once, when they were small, and cannot say where it is."),
 ("Timetable, fall 1957","The final timetable for the line, which lists four trains a day in each direction.","The last train is the 9:40. Below it is a blank line, which the printer said was left there on purpose. The printer could not remember whose purpose."),
 ("Evening newspaper","An evening edition dated November 2, 1957. In good condition.","It is still being read. The crossword is finished apart from one clue. The passenger does not want to be told."),
 ("Letters from the railroad company","Correspondence about late trains and refunds.","One apology for the delay arrives each November, with a voucher for a cup of coffee. The company went out of business in 1971. There are fifty-six letters from after that."),
],
"tamsen-ridge":[
 ("Dispatcher’s log, 1961 to present","A daily record of weather reports received by the ranger station.","Every report since October 3, 1961, with the next day’s weather written beside it. There is a column for corrections, which is empty."),
 ("Radio set","Equipment removed from the lookout when it closed. In good condition.","It is kept in a cupboard at the ranger station and is not plugged in. The cupboard is a few degrees warmer after 6:00 p.m., and is used for drying gloves."),
 ("Photograph of the lookout, 1961","Taken on the last day of operation. Shows the desk, the chair and a view of the valley.","The view shows rain. It was a clear day. It rained on the day after."),
 ("Cloud chart","A printed chart used by lookout staff to identify clouds.","One type of cloud has been added at the bottom, neatly, with a drawing. It was seen for the first time in 2009."),
],
"quill-flat":[
 ("Survey records, 1977 to 2024","Measurements of the marker’s position, with the date of each correction.","There are 31 corrections, all of them accurate, all of them carried out carefully, and all of them wrong."),
 ("Photographs, one month","Taken by an automatic camera in 1978. Used to study soil movement.","There is one photograph for each hour. The marker does not move. In the last week, a bush passes from left to right, followed by a fence post and part of the road."),
 ("Concrete, one block","Used to stabilize the marker. Removed in 1978.","Four feet on each side, with no cracks. It is now used as a picnic table, and has not moved since it was given something to do."),
 ("Star readings, 2025","A check of the marker’s position by astronomical methods.","The first check made by looking up. The marker was compared with the stars and agreed with them. Everything else on the flat did not."),
],
"lake-ansel":[
 ("Photographs, 1993 to present","Taken each winter from the shore to record ice conditions.","The hut is in the same spot in every one. The curtains were changed in 2006. They are nicer now."),
 ("Ice measurements","Thickness of the ice on the lake, recorded weekly during the winter.","Measured at a safe distance from the hut. The ice has never been more than two inches thick while it was there. It becomes thicker on the day after it leaves."),
 ("Playing card","One card, found on the shore. Lost property.","The four of hearts, dry, found in April 1994. A crew member put it back on the ice the next winter. The hand on the table that day was a card short, and then it was not."),
 ("Fish, one","A sample taken to record species in the lake.","Left on the shore in 2015 on a clean plate, cooked. It is not a species that lives in the lake. The crew reports that it was very good."),
],
"marrow-swamp":[
 ("Plaster casts, 1984 to present", "Casts of footprints found beside the boardwalk, which are kept for training.", "There are 514, one for each month, and no two match. They are stored in order, and all of them are kept facing the door."),
 ("Map of the boardwalk", "Shows the boardwalk, the viewing platform and the parking area.", "The starting point is marked for every line, and it is always the same place, to within an inch. Divers have looked. There is nothing there, but the water is a little warmer."),
 ("Towels, box of twelve", "Cleaning supplies. Not considered relevant.", "White cotton. One is used each month and is returned damp. In 2003, one was returned folded, with a pressed flower inside it."),
 ("Audio recording, May 1, 1984", "A recording made overnight, containing frogs, insects and footsteps on the boardwalk.", "Footsteps at 4:00 a.m. Two voices say good morning. A third says: is it? The tape was made by two people, who agree that only one of them was answered."),
],
"lakebed-compass":[
 ("Brass compass", "A pocket compass with a hinged lid, in working order, held as lost property under number 88-014.", "Drawer 14. Checked at 8:17 each evening. It weighs slightly more than it did in 1988."),
 ("Sign-out tag, 1974", "A paper equipment tag found in a separate file. Withheld for privacy.", "Made out to E. Sorrel. Reason given: one last reading. The box for the return date has been filled in, and has been covered with tape by order of the Director. "+CLUES["compass"]),
 ("Drawer log", "A daily record of the condition of the compass, with the initials of each inspector.", "The same bearing every night since October 11, 2003. One entry, from 2018, is not in the handwriting of any current employee."),
 ("Sand sample", "Ordinary lakebed sand, collected at the place of discovery.", "Damp when it was collected, and still damp. It is stored in a sealed jar, and the shape in it has not changed."),
],
"saint-orrin":[
 ("Tickets, 15", "Collected at the exit. All are valid, and one was counted twice.", "Fourteen are from 2003. One is on paper last used in 1974. It has been punched for a return journey."),
 ("Group photograph", "Taken by a staff member on the morning of the tour. Withheld for privacy.", "It shows fifteen people, although the photographer remembers fourteen. The spaces between them are even, as if there had been no need to move over."),
 ("Ticket desk log", "The handwritten record of visitors for the day, which contains a counting error.", "Contains no errors. The clerk’s last note of the evening reads: all back."),
 ("Drawing by the desk clerk", "A sketch of the view from the ticket desk. Not considered relevant.", "A valley with a river, a landing and a small boat with one person in it. The clerk does not remember drawing it."),
 ("Annual survey answers, 2004 to 2026", "A yearly record of visitor satisfaction, in which all responses are positive.", "Twenty-three years of answers from fifteen people. In the first year, one of them did not know how to use a mobile phone. The interviewer thought it was charming."),
],
"staff-guidance":[
 ("Caller survey results", "A summary of 500 responses, with the number of follow-up questions for each explanation.", "501 responses from 500 callers. The extra one is polite and well informed, and asks what year the survey was held."),
 ("Summary on drainage", "A one-page guide for personnel, sent to all offices.", "Sent to all offices, none of which has asked a question about it. That is considered proof that it works."),
 ("Swamp gas statement, 1951", "The Department’s first statement on swamp gas, which is no longer in use.", "Retired with honors and framed. It hangs in the Public Information hallway, where there have been two reports of an odor."),
 ("Recording of the bison request", "A short recording. Not considered relevant.", "One caller asked to speak to the bison. Staff explained that the bison is only on the seal. The caller said: then who have I been talking to?"),
],
}
import casetext as CT
import casedocs,re
def bar(t): return f'<span class="pub"><span class="bar" aria-hidden="true">{t}</span><span class="sr">[redacted]</span></span><span class="int reveal"> {t}</span>'
def title(c,v): return v(c["title"],c["cleared_title"]) if "cleared_title" in c else c["title"]
def profile(slug):
    """A link to the person on the staff page who looks after this place, if there is one."""
    import staff
    return "".join(f'<li><a href="staff.html#{s["id"]}">Staff profile: {s["name"]}</a></li>' for s in staff.STAFF if s["id"]==slug and isinstance(s["name"],str))
def contents(h):
    """Gives every section of a case file an id made from its public title and fills in the On this page menu."""
    toc=[]; seen=set()
    def one(m):
        i=re.sub(r"[^a-z]+","-",re.sub("<[^>]+>","",re.sub(r'<span class="int">.*?</span>',"",m[2])).lower()).strip("-")
        assert i and i not in seen,("two sections with the same name",i); seen.add(i)
        toc.append(f'<li{" class=int" if "int" in (m[1] or "") else ""}><a href="#{i}">{m[2]}</a></li>'.replace("class=int",'class="int"'))
        return f'{m[1] or ""}<h2 id="{i}">{m[2]}</h2>'
    h=re.sub(r'(<div class="int[^"]*">\s*)?<h2>(.*?)</h2>',one,h)
    return h.replace('<ul class="sidelist"></ul>',f'<ul class="sidelist">{"".join(toc)}</ul>',1)
def render(c,v,all_): return contents(layout(c,v,all_))
def layout(c,v,all_):
    D=lambda place:casedocs.after(c["slug"],place,v,bar)
    form,office,rp,ri=PAPER[c["slug"]]
    n=all_.index(c); step=lambda k,l:f'<a class="{l.lower()}" href="case-{all_[k]["slug"]}.html"><span>{l} case</span>{title(all_[k],v)}</a>'
    pager=(step(n-1,"Previous") if n else "")+(step(n+1,"Next") if n+1<len(all_) else "")
    t={x["slug"]:x for x in all_}
    d=CT.detail(v,bar).get(c["slug"],{}); c={**c,**{k:d[k] for k in("told","found","time") if k in d}}; c["time"]=CT.extend(c["time"],d,bar)
    return f'''
<section class="pagehead casehead">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li><a href="records.html">Reading Room</a></li><li aria-current="page">{c["no"]}</li></ol></nav>
    <h1>{title(c,v)}</h1>
    <p>{c["intro"]}</p>
    <div class="marking"><p>{v("Approved for public release","Cleared personnel only")}</p><p>{v("Reviewed by the Office of Public Information. Distribution is unlimited.","Unauthorized disclosure is prohibited. Do not copy or remove from Department premises.")}</p></div>
  </div>
</section>
<section>
  <div class="wrap office aboutpage annual officepage casepage">
    <div class="panel glance">
    <h2 id="details">Case details</h2>
    <dl class="facts">
      <div><dt>Case number</dt><dd>{c["no"]}</dd></div>
      <div><dt>Location</dt><dd>{c["place"]}</dd></div>
      <div><dt>{"Issued" if c["slug"]=="staff-guidance" else "Opened"}</dt><dd>{c["date"]}</dd></div>
      <div><dt>Status</dt><dd class="status">{c["status"]}</dd></div>
      <div><dt>Responsible office</dt><dd><a href="office-{office.lower().replace(" ","-")}.html">{office}</a></dd></div>
      <div><dt>{"Last revised" if c["slug"]=="staff-guidance" else v("Findings issued","Last revised")}</dt><dd>{rp if rp==ri else v(rp,ri)}</dd></div>
    </dl>
    </div>
    <nav class="panel toc" aria-label="On this page">
      <h2 id="contents">On this page</h2>
      <ul class="sidelist"></ul>
    </nav>
    <div class="office-main">{CT.countdown() if c["slug"]=="harrow-basin" else ""}
    <div class="versions">
    <div class="told">
      <h2>{v("Summary of findings","Public explanation")}</h2>
      <p>{c["told"]}</p>
    </div>
    <div class="int found">
      <h2>Internal finding</h2>
      <p>{c["found"]}</p>
    </div>
    </div>{CT.background(d,v)}{D("background")}
    <h2>Timeline</h2>
    <ol class="rows timeline">
{chr(10).join(f'      <li><h3>{a}</h3><p>{b}</p></li>' for a,b in c["time"])}
    </ol>{D("timeline")}{CT.readings(d,v)}{D("readings")}{CT.statement(d,v)}{CT.since(d,v)}{D("since")}{CT.rules(d,v)}
    <h2>{v("Attachments","Evidence")}</h2>
    <ol class="rows exhibits">
{chr(10).join(f'      <li><h3><span class="meta">Exhibit {"ABCDEFGH"[k]}</span>{a}</h3><p>{v(p,q)}</p></li>' for k,(a,p,q) in enumerate(EXHIBITS[c["slug"]]))}
    </ol>
    <div class="int panel memo message"><h2>Note to file</h2><p>{c["note"]}</p></div>
    <h2>Assigned personnel</h2>
    <dl class="people">{"".join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in c["people"])}</dl>
    <h2>Related records</h2>
    <ul class="sidelist linkgrid">{"".join(f'<li><a href="case-{s}.html">{title(t[s],v)}</a></li>' for s in c["rel"])}{profile(c["slug"])}</ul>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <p class="formline">{form}. Case {c["no"]}. {v("Public copy. Pages 2 through 9 withheld.","Complete copy. Return to the {o} when finished.".replace("{o}",office+" office"))}</p>
    <p class="pub nudge"><button type="button" class="clearlink">Department personnel: view the complete copy</button></p>
    <nav class="pager" aria-label="Other cases">{pager}</nav>
  </div>
</section>'''
