"""The full-length sections of a case file. All are optional: a case without an entry keeps the short layout.
Text is (public, cleared). R("...") is hidden by a redaction bar in the public view.
more: a sentence to add to each timeline entry. readings: table of (label, public, cleared); public None means cleared view only. since: what happened afterward. rules: (public title, text, cleared title, text)."""
def detail(v,R): return {
"lantern-caves":dict(
 told="Survey crews recorded different depths for the lower level on three separate days. The survey line and a steel tape were both tested and found to be accurate. The inconsistent results were attributed to measurement error caused by loose rock and poor footing.</p><p>As a precaution, the survey was discontinued and the lower level was closed. It remains closed all year to protect roosting bats. The upper galleries are not affected and are open to visitors in summer.",
 found="The lower level deepened by seven feet in five days, and only while it was being measured. On the evening of May 10, Chief Surveyor Edith Sorrel went down alone to take one last reading. She did not return.</p><p>Her line is still tied at the entrance. It is still tight. The Department has not measured the lower level since that night. It has grown by eleven feet.",
 background=[
  ("Lantern Caves is a natural limestone cave in southern New Mexico. It has two parts: the upper galleries, which are wide and mostly level, and the lower level, which is reached by a single vertical shaft. The cave has been open to visitors since 1938.",
   "Lantern Caves is a limestone cave with two parts. The upper galleries are ordinary. The lower level is reached by a single shaft. Early visitors named the cave for a light they saw at the bottom. No lantern had been left there."),
  ("In 1968, a survey recorded the lower level at 212 feet. In May 1974, a team of five returned to confirm that figure before new handrails and lighting were installed. The work was expected to take three days.",
   "The 1974 survey was routine. A team of five was sent to confirm a number so that handrails could be ordered. The handrails were delivered on May 14. They are still in the parking lot."),
 ],
 readings_title=("Recorded depth of the lower level","Every known reading"),
 readings=[
  ("1968 survey","212 feet","212 feet"),
  ("May 6, 1974","212 feet","212 feet"),
  ("May 8, 1974","Withheld","216 feet"),
  ("May 9, 1974","Not measured","Not measured. No change"),
  ("May 10, 1974, 2:00 p.m.","Withheld","219 feet"),
  ("May 10, 1974, night",None,"One reading. Not handed in"),
  ("May 30, 2026",None,"230 feet, by phone app"),
 ],
 readings_note=("Note: Withheld readings were affected by measurement error and should not be used for planning.","Note: The depth changes only when somebody measures it. The Department stopped in 1974."),
 time=[
  ("Monday, May 6","The survey team arrives at 9:00 a.m. and sets up at the main entrance. The lower level is measured with a weighted line and recorded at 212 feet. The figure matches the 1968 survey, and work proceeds as planned."),
  ("Wednesday, May 8",f'A second measurement is taken to confirm the first. The result is {R("216 feet, using the same line")}. The line is checked against a steel tape and found to be accurate. The team repeats its safety checks and stops work for the day.'),
  ("Thursday, May 9",f'No measurements are taken. The team places painted markers on the cave floor and observes them for six hours. The markers {R("do not move. The depth changes only when someone measures it")}. Weather at the surface is clear and dry.'),
  ("Friday, May 10, 2:00 p.m.",f'A final measurement gives {R("219 feet")}. The deputy director calls off the survey, and all personnel are ordered to the surface. Equipment is counted and returned to the truck.'),
  ("Friday, May 10, 9:30 p.m.",f'{R("E. Sorrel signs out a line and her compass, giving the reason as one last reading. Neither is signed back in. The clerk offers to wait up. She says there is no need")}.'),
  ("Saturday, May 11",f'{R("Her line is found tied at the entrance. It is pulled tight and runs down out of sight. Her coat is folded beside it")}. A search begins at 6:20 a.m. and continues for eleven days with support from local volunteers.'),
  ("May 20","The lower level is closed for the bat roosting season. A temporary fence is replaced by a locked steel gate. The closure has been renewed every year since."),
 ],
 statement_title=("Statement of the deputy director","Statement of Thomas Akana, May 22, 1974"),
 statement=[
  ("Thomas Akana, Deputy Director of Field Operations, confirmed that all equipment was tested before and after the survey and that the correct procedures were followed.","We found the knot first. It was hers, and it was tied properly. Edith did not rush a knot in her life."),
  ("The full statement has been withheld to protect personal privacy.","I put my hand on the line. It was tight, the way it is when somebody is on it. I gave it one pull, so that she would know we were there. It pulled back, once."),
  ("","I have been asked to take that last part out. I have read it again, and I am leaving it in."),
 ],
 since_title=("Site history since 1974","Site record since 1974"),
 since=[
  ("1974","A steel gate is installed at the top of the shaft. Crews begin inspecting the entrance every day.","A gate is installed. It has a gap at the bottom, the width of one line. Two people are assigned to watch until she comes back up."),
  ("1988","The upper galleries receive new lighting and handrails, and guided tours resume.","Her compass is found in Nevada. The watch is told that evening. The line moves for the first time, by about an inch, and is still again."),
  ("1991","Field notes from the 1974 survey are copied by hand and added to the archive, where they are available to other agencies.","Three pages of her notes are found, dated after May 10, 1974. One of them describes the gate. The gate was not there when she went down."),
  ("2014","Survey records are reviewed by the Office of the Director as part of a wider review of historical files. The closure is renewed.","Director Amory visits alone in her first month. She asks the watch to wait by the road. The log for that hour is in her handwriting. It says: tight."),
  ("2018","The tour schedule is reduced because of staffing. Daily inspections of the entrance continue without interruption.","One of the two people on watch vanishes in the middle of a sentence. The log for that night still has two signatures. The line stays tight."),
  ("2026","Summer tours run from June 15 to September 7. Measuring devices are no longer permitted. See <a href=\"notices.html#n-2026-08\">notice 2026-08</a>.","On May 30, a visitor aims a measuring app at the shaft. The lower level deepens by four inches before the phone is taken away. The last reading shows a second figure, standing at the bottom. See <a href=\"notices.html#n-2026-08\">alert 2026-08</a>."),
 ],
 rules_title=("Visiting Lantern Caves","Instructions for the watch"),
 rules=[
  ("Guided tours","Tours of the upper galleries are offered in summer, in groups of up to twelve. They last about one hour and follow a lit path with handrails. Visitors should wear sturdy shoes and bring a warm layer.",
   "The watch","Two people, day and night, in shifts of eight hours. One watches the line. The other watches the first. Write down what the line is doing every hour, even if it is the same."),
  ("Measuring devices","Tape measures, laser devices and measuring apps are not permitted, because they disturb roosting bats. Personnel may ask visitors to leave these items in their vehicles.",
   "The line","Do not pull on it, tie anything to it or call down the shaft. If it is pulled from below, write down the time. Do not guess what she means by it."),
  ("The lower level","The lower level is closed all year. Please do not climb the gate or lean over the shaft. The closure is reviewed every spring.",
   "If the line goes slack","This has not happened. If it does, do not pull it up. Unlock the gate, switch on the light and put the kettle on."),
 ]),
"cold-ferry":dict(
 told="A survey crew reported an object above the north end of the refuge on the morning of August 14, 1951. The object was identified as a weather balloon that had drifted off course and become caught in still air. It was expected to come down on its own.</p><p>Aircraft are prohibited from flying below 2,000 feet over the refuge in order to protect nesting birds. The refuge is open to visitors on foot and by boat.",
 found="A solid metal sphere, about 30 feet across, is standing still at 900 feet. It casts no shadow, gives off no heat and does not respond to wind. Two attempts to lower it failed, and both cables were returned.</p><p>It has not moved since 1951. It has not aged. The airspace is closed to prevent a collision, because the object would not be the one to give way.",
 background=[
  ("Cold Ferry Wildlife Refuge covers a wide area of wetland and low hills in western Alaska. It is named for a river crossing that closed in the 1920s. In 1951, the Department sent a four-person crew to survey the northern boundary, which had never been mapped in detail.",
   "The crew was sent to draw a line around an empty place. It was the junior surveyor’s first assignment. Edith Sorrel looked up to check the weather and asked the others how long that had been there. Nobody had noticed it. All of them had been standing under it for an hour."),
  ("The survey was completed the following month by a second crew. The boundary it recorded is still in use today.",
   "The former ferry operator was interviewed in September. The operator said that it had always been there, and that people stopped mentioning it after a while. The operator could not remember who had mentioned it first."),
 ],
 more=["The crew leader records the time and position in the survey log.","The measurements are repeated before noon with the same result.",'The aircraft returns to base without damage. The pilot reports that the object felt {R}.',"The cable is inspected before use and is in good condition.","The truck is still in place and has not been moved. The first cable is recovered nearby, in the same condition.","Equipment is packed and returned to the supply office.","Signs are posted at the river landing and at the nearest airfield."],
 more_hidden={2:"closer than it looked"},
 readings_title=("Aircraft and weather observations","Recorded height of the object"),readings_cols=("Year",("Result","Height")),
 readings=[("1951, August","Balloon observed","900 feet"),("1951, September","Clear","900 feet"),("1974","Clear","900 feet"),("2001","Clear","900 feet"),("2026","Clear","900 feet")],
 readings_note=("Note: Observations are made from the ground during annual inspections.","Note: The ground beneath it has risen by two inches since 1951. The object has risen by two inches."),
 statement_title=("Statement of the site observer","Letter left in the observer’s hut, 1952"),
 statement=[("The first site observer reported normal conditions throughout the season and recommended improvements to the hut.","To whoever has the hut next. It does not do anything. You will find that harder than you expect."),
  ("The full letter has been withheld to protect personal privacy.","Around the third week you will start saying good night to it. That is all right. We all do. Around the fifth week you will feel that you have been rude if you forget."),
  ("","The stove sticks. The view is better than you would think. Bring a chair.")],
 since_title=("Site history since 1951","Site record since 1951"),
 since=[
  ("1951","A seasonal observer is assigned to the refuge to record weather and bird activity. The post has been filled every year since.","S.H.I.E.L.D. asks to borrow the object. Its truck is returned with a knot in it. See the <a href=\"interagency.html#cold-ferry\">interagency letters</a>."),
  ("1958","New rope and cable standards are introduced for all survey crews.","Edith Sorrel invents a knot and teaches it to her crew. Thomas Akana recognizes it and says nothing for sixteen years."),
  ("1986","The observer’s hut is rebuilt with better insulation and a new stove.","The hut is moved ten feet to the east. The next morning, the observer finds that the object is still directly overhead."),
  ("2018","Observations continue without interruption.","The observer vanishes. The daily report for that day is filed anyway. It is identical to the others, and it is in pencil."),
  ("2026","The flight restriction is renewed for a further year. See <a href=\"notices.html#n-2026-11\">notice 2026-11</a>.","On the 75th anniversary, both cables are found coiled and tied, in locked storage, in different buildings. See <a href=\"notices.html#n-2026-11\">alert 2026-11</a>."),
 ],
 rules_title=("Visiting Cold Ferry","Instructions for the observer"),
 rules=[
  ("Pilots","Aircraft must remain above 2,000 feet at all times, including helicopters and drones. The restriction applies all year. Pilots who need to land in an emergency should follow normal procedures.","The report","File one every day. You may write your own, but you will find that the old one is still correct."),
  ("Walkers and boaters","The refuge is open to visitors on foot and by boat. Keep a distance of at least 100 yards from nesting areas, and carry out all litter. There are no facilities at the river landing.","The shadow","Check for it at noon. There should not be one. If there is, find out what it belongs to before you look up."),
  ("Wildlife","Do not feed or approach wildlife. Bears are active from May to October. Visitors should travel in groups and store food in sealed containers.","Leaving","Your replacement will arrive on the same boat that takes you home. Write them a letter. Do not frighten them. Mention the stove."),
 ]),
"harrow-basin":dict(
 told="Six microphones recorded sound in the basin over nine nights. The recordings contain a low, steady tone that rises and falls and may resemble speech. The tone was attributed to wind passing over the rim of the basin and through gaps in the rock.</p><p>The basin is closed from time to time for trail maintenance. It is currently closed through March 31, 2027, while crews replace fencing and signs.",
 found="The voice has no identifiable source and does not diminish with distance. It counted down for two days, one number each hour. It then read out the names of the survey crew and a fifth name, belonging to a child who would not join the Department for another 26 years.</p><p>The hum returned on March 9, 2026. On December 14 it became a voice again. It is counting down by one each day. It will reach zero on March 9, 2027.",
 background=[
  ("Harrow Basin is a shallow, bowl-shaped valley about two miles across. Local residents have described a humming sound in the basin since the 1890s, usually on calm nights. In 1962, the Department agreed to study the sound at the request of the county.",
   "People near the basin had always heard it hum. They did not mind. The county asked for a study only after the hum stopped, in the spring of 1962. The residents said that it felt as though something had taken a breath."),
  ("A crew of four was assigned for nine nights, with six microphones and a recording van. The van was parked on the rim, one mile from the nearest microphone.",
   "Four people were sent with six microphones. They were told to record the wind. There was no wind on any of the nine nights. The weather log has been corrected to include some."),
 ],
 more=["Each microphone is tested before sunset and connected to the van by cable.","A second set of batteries is installed as a precaution.","The microphone is taken back to the van and placed in its case.","The crew works in shifts so that somebody is always listening.","The van’s clock is checked against the radio and found to be correct.","The van leaves the basin at noon. The road is in good condition.","Notices are posted at both entrances. The closure is renewed the following spring."],
 readings_title=("Recordings by date","What the voice has said"),readings_cols=("Date",("Recording","Content")),
 readings=[("September 4, 1962","Wind","Too quiet to follow"),("September 10, 1962","Wind","A number, every hour"),("September 12, 1962, 3:00\u00a0a.m.","Withheld","Five names"),
  ("March 9, 2026",None,"A hum"),("December 14, 2026",None,"85"),("December 18, 2026",None,"81"),("March 9, 2027",None,"Zero")],
 readings_note=("Note: The final recording was damaged and is not available.","Note: The last line has been filled in by calculation. No names have been read so far."),
 statement_title=("Statement of the recording crew","Statement of a technician, September 14, 1962"),
 statement=[("The recording crew confirmed that all equipment was tested daily and was in working order throughout the survey.","It said my name the way a teacher does, off a list, in the morning. It was not unkind. I nearly said that I was here."),
  ("The full statement has been withheld at the crew’s request.","It read the four of us, and then one more. Then it stopped, and it left a gap. It was waiting for the fifth one to answer."),
  ("","We looked at each other. Edith wrote the name down and asked whether anyone had a child.")],
 since_title=("Site history since 1962","Site record since 1962"),
 since=[
  ("1962","The basin is closed for trail maintenance. Local residents are informed at a public meeting.","The basin is closed. At the public meeting, somebody asks whether the wind knew anyone else. The meeting is ended early."),
  ("1983","Overnight inspections are carried out during the summer.","A night crew reads a novel aloud to pass the time. The wind drops, and the insects stop. They do not start again until the crew comes back and finishes the book."),
  ("1988","Historical recordings are copied to protect the original tapes.","A records officer named June Whitlock hears that a ranger called Ray Dufresne has found a compass. She has heard the name before. She plays tape 6 to be sure."),
  ("2009","Ray Dufresne is appointed Director of Field Operations, which is responsible for the site.","Ray Dufresne becomes responsible for the basin and asks to hear tape 6. The room is left open. Director Dufresne listens once and says: well, it got that right."),
  ("2026","The closure is extended through March 31, 2027. See <a href=\"notices.html#n-2026-19\">notice 2026-19</a>.","The hum returns, and then the voice. The crew on the rim hears it without equipment for the first time. See <a href=\"notices.html#n-2026-19\">alert 2026-19</a>."),
 ],
 rules_title=("Information for visitors","Instructions for the perimeter crew"),
 rules=[
  ("Closure","The basin and all access roads are closed. Please do not climb fences or walk around gates. The closure will be reviewed in March 2027, and an update will be published in <a href=\"notices.html\">Notices</a>.","Names","Use numbers. Leave name badges, letters and engraved items in the truck. If you hear your name, leave. Do not answer, and do not run. It has not started to hurry."),
  ("Noise","Visitors on nearby roads may hear a low hum from maintenance equipment. It is not harmful. The sound is most noticeable at night, when other noise is low.","The count","It comes at 3:00 a.m., once. Write the number down. If it is not the number you expected, call the Director before you call anyone else."),
  ("Other places to visit","Similar trails are available at several nearby sites. Rangers can suggest routes for all levels of experience. Parking is free at most of them.","March 9","All offices will be staffed. Bring nothing with your name on it. If a list is read, somebody will need to write it down. That person has not been chosen. Several have offered."),
 ]),
"pell-harbor":dict(
 told="Fishing crews reported a light at the former Pell Harbor station in the autumn of 1967. The tower was taken down in 1938, and no light has been installed since. The sightings were attributed to light from passing vessels reflecting from wet stone along the shore.</p><p>The former station grounds are open to visitors all year. The foundation of the tower can be seen from the harbor path.",
 found="The light shines each night from the height of the old lamp room, 90 feet above an empty foundation. It keeps the schedule that the station used before it closed. It can be seen from the shore and from the water, but never by anyone standing beneath it.</p><p>Every ship that has followed it has arrived safely. The Department has no reason to stop it and has not found anyone to ask.",
 background=[
  ("Pell Harbor station was built in 1871 to guide fishing boats past a line of rocks at the harbor entrance. It was operated by five keepers over 67 years. The station closed in 1938, after a new light was built on the opposite point.",
   "The station had five keepers. Four of them are buried in the town. The last one was asked to put out the light on the final evening, in 1938. The keeper went up to do it. The tower was empty the next morning, and it was assumed that the keeper had left early."),
  ("The tower was taken down over three weeks, and the stone was used to repair the harbor wall. The lamp was sent to a museum. The Department was asked to look into reports of a light in 1967.",
   "The lamp was sent to a museum, where it is still on display. It has been noticed that the glass is warm in the mornings. The museum has put up a sign asking visitors not to touch it."),
 ],
 more=["The foundation is left in place. A small sign is added in 1940.","The crew is experienced and knows the harbor well. The night is clear, and the sea is calm.","The timing is repeated on the following night with the same result.","The two groups compare notes by radio. The weather is clear.","The tide was out, and there had been no rain.","A new edition of the chart is printed the following year with no changes.","A handrail is added to the harbor path."],
 readings_title=("Interval between flashes","Interval between flashes"),readings_cols=("Year","Interval"),
 readings=[("1936, station open","8 seconds","8 seconds"),("1938, station closed","None","8 seconds"),("1967","Reflection","8 seconds"),("1996","Reflection","8 seconds"),("2026","Reflection","8 seconds")],
 readings_note=("Note: The station’s published interval was one flash every eight seconds.","Note: One flash in every hundred is late. In 2026 it was one in ninety-nine. Whoever it is may be getting tired."),
 statement_title=("Statement of a fishing captain","Statement of a fishing captain, November 1967"),
 statement=[("A local captain confirmed seeing a light on several occasions and agreed that it could have been a reflection.","My father told me to steer for that light, so I steer for it. I have done it for nineteen years. It never came to me to check whether there was a building under it."),
  ("The full statement has been withheld to protect personal privacy.","I was asked if it frightened me, now that I knew. I said that I have been frightened out there plenty of times. That is the part of the night when I stop.")],
 since_title=("Site history since 1967","Site record since 1967"),
 since=[
  ("1967","The station grounds reopen, and a path is built along the harbor wall.","The light is left on the charts. No note is added. Crews who ask are told that it is reliable."),
  ("1978","Repairs are made to the harbor wall after a winter storm.","A storm puts out every light on the coast except one. Six boats come in on it. Their crews send a cake to the station, addressed to the keeper. It is left on the foundation. The plate is found washed."),
  ("2018","The station grounds remain open with reduced staffing.","For one night, the light does not flash. It stays on, steadily, until morning. Every boat that was out comes home, including two with nobody aboard."),
  ("2026","The path is inspected in October, and the foundation is found to be in good condition.","The footprints are fresh. There are now two sets. The second set is smaller, and it goes up but does not come down."),
 ],
 rules_title=("Visiting Pell Harbor","Instructions for personnel"),
 rules=[
  ("Station grounds","The grounds are open from sunrise to sunset throughout the year. Visitors may walk on the foundation. The stone can be slippery after rain, and children should be supervised.","The foundation","Do not try to climb. There is nothing there, and it is ninety feet high. If you find your foot on a step, take it off again."),
  ("Harbor path","The path is level and about half a mile long. Parts of the wall were built with stone from the original tower, and some of the keepers’ initials are still visible.","The wall","The initials of all five keepers are cut into the stone. There is a sixth set, which is new. Do not trace them with a finger."),
  ("Boats","Boat crews should use current charts and follow all posted lights. Local conditions can change quickly, especially in winter.","Boats","If you are on the water after dark and see the light, follow it. Everyone else has."),
 ]),
"section-40":dict(
 told="An inspector reported a ringing sound in an open field in March 1979. The sound was traced to a damaged utility line, which carried noise from nearby equipment across flat ground. The line was repaired, and no further action was required.</p><p>Section 40 is federal land that is leased for grazing. Visitors may cross it on foot and are asked to close all gates.",
 found="No telephone or utility line has ever been installed in Section 40. The ringing comes from a point about four feet above the ground. A person who stands there and says hello will be answered.</p><p>The ringing matches a telephone on the desk of June Whitlock, in another state. That telephone is not connected either. When one rings, so does the other.",
 background=[
  ("Section 40 is one square mile of level grassland in western Kansas. It has been in federal ownership since the 1930s and has never been built on. The nearest house is four miles away.",
   "There is nothing in Section 40. There are no caves within two hundred miles. This was checked in 1979, and again after the soil samples came back."),
  ("The Department inspects fences and gates on the land twice a year. The inspection in March 1979 was routine and was expected to take one morning.",
   "The inspector had checked the same fence for eleven years. The inspector was asked why the ringing had been reported at all, and said that nobody lets a phone ring twelve times unless it matters."),
 ],
 more=["The inspector walks toward the sound and marks the place with a fence post.","The company sends a technician, who inspects the area on foot and finds no damage.","A second member of the team starts a tape recorder.","","The sides of the excavation are supported with timber. Soil samples are taken at every foot.","The grass is replaced, and the fence post is removed.","The leaseholder is informed and has no questions."],
 readings_title=("Reports by date","What the caller asked"),readings_cols=("Date",("Result","Question")),
 readings=[("March 3, 1979","Ringing reported","Not answered"),("March 8, 1979","Ringing reported","How deep are you?"),
  ("November 2, 2003",None,"What year is it?"),("January 8, 2004",None,"What year is it?"),("May 10, 2011",None,"What year is it?"),("2018",None,"Is everyone all right?"),("October 2023",None,"What year is it?"),("October 11, 2026",None,"What day is it?"),("December 21, 2026",None,"What day is it?")],
 readings_note=("Note: No reports have been received since the repair.","Note: From 2003 onward, calls were answered at the second telephone in Public Information. The field rang each time."),
 statement_title=("Recording made on March 8","Recording made on March 8, complete"),
 statement=[("The recording is 52 seconds long. It contains background noise and is not clear enough to transcribe.","Hello?"),
  ("","Oh, good. How deep are you?"),
  ("","We’re at ground level, ma’am."),
  ("","Then I have a way to go yet. Thank you. You have been very helpful."),
  ("","The line closes. Water can be heard dripping for thirty-one seconds.")],
 since_title=("Site history since 1979","Site record since 1979"),
 since=[
  ("1979","The land returns to grazing, and a new fence is installed.","A fence is installed around the center of the field. Cattle do not go near it. They stand along the edge in the evenings, facing in."),
  ("2004","Older records are reviewed by Public Information.","June Whitlock hears the 1979 recording for the first time. She plays it four times, closes the door and calls the field team that made it. She asks only whether the woman sounded tired."),
  ("2018","Inspections continue on a reduced schedule.","It rings for an hour. June Whitlock answers on the desk. The caller has never asked about anyone else before."),
  ("2026","The fence is inspected in November and found to be in good condition.","It rings on October 11 and December 21. The dial tone can now be heard at the surface. In 1979 it was loudest at ten feet."),
 ],
 rules_title=("Visiting Section 40","Instructions for personnel"),
 rules=[
  ("Access","Visitors may cross the land on foot during daylight. There are no marked trails, and the nearest parking is on the county road. Please close every gate, even if it was open when you arrived.","If it rings","Do not answer. It will be answered at the other end. Write down the time and the number of rings."),
  ("Livestock","Cattle may be present from April to November. Keep a safe distance, and keep dogs on a leash.","If it does not stop","After twelve rings, it is acceptable to answer. Say hello. Be polite. Tell her the truth, and tell her the date."),
  ("The fenced area","A small area in the center of the field is fenced to protect new grass. It has no public access.","Digging","Do not dig. Ten feet was enough. She was told ground level, and she is relying on it."),
 ]),
"lakebed-compass":dict(
 told="A brass compass was found on federal land by a ranger on routine patrol. It is of a type used by survey crews in the middle of the last century and is in good condition. It is held as lost property.</p><p>No claim has been received. The compass can be returned to its owner, or to a member of the owner’s family, once ownership has been confirmed.",
 found="The item is the compass signed out by Edith Sorrel in 1974. It does not point north. It points to the last person to hold it. Before Ranger Dufresne picked it up, the needle pointed southeast, toward Lantern Caves, and slightly down.</p><p>It should have followed Dufresne from then on. On August 1, 1988, it stopped. It did not move again for fifteen years. Since October 11, 2003, it has pointed to Utah. Somebody there has held it, and nobody knows when.",
 background=[
  ("The lakebed is a level, dry area that is occasionally used for recreation. Rangers visit it several times a year to remove litter and check for abandoned vehicles. Objects found there are recorded and stored in case the owner comes forward.",
   "The lakebed is 600 miles from Lantern Caves by road. It has been dry for nine thousand years. When the compass was found, there was damp sand beneath it, in the shape of a hand."),
  ("The compass is made of brass, with a glass face and a hinged lid. It was made in the 1940s. Many compasses of this type were issued to survey crews, and they are often found on public land.",
   "It was issued to Edith Sorrel in 1951, on her first day. She carried it for twenty-three years. Colleagues said that she never seemed to look at it."),
 ],
 more=["The weather is hot and still.","The ranger checks the reading against a second compass.","The ranger places it in a paper bag and completes a report.","A description is added to the catalog.","The change is recorded in the storage log.","A new storage number is assigned."],
 readings_title=("Condition checks","Recorded bearings"),readings_cols=("Date",("Result","The needle points to")),
 readings=[("July 19, 1988","Good condition","Lantern Caves, and down"),("July 20, 1988","Good condition","Ranger Dufresne"),("August 1, 1988","Good condition","Stopped"),("October 11, 2003","Good condition","Southern Utah"),("December 21, 2026","Good condition","Southern Utah")],
 readings_note=("Note: The compass is inspected daily as part of normal storage procedures.","Note: A bearing gives a direction and not a distance. It has been pointed out that Lantern Caves cannot be reached by following it. It has also been pointed out that she never said she was lost."),
 statement_title=("Statement of the ranger","Statement of Ranger Dufresne, July 21, 1988"),
 statement=[("The ranger confirmed the time and place of the discovery and reported nothing unusual.","I have carried a compass since I was nine. This is the first one that ever seemed pleased to see me."),
  ("The full statement has been withheld to protect personal privacy.","I asked who E.S. was. Nobody in the room would say. One of them, a records officer, asked me to spell my last name. Then she asked me to spell it again, and went out to make a telephone call."),
  ("","When she came back, she asked where I had been in September 1962. I told her: kindergarten.")],
 since_title=("Storage history since 1988","Storage record since 1988"),
 since=[
  ("1988","The compass is moved to a protected drawer and inspected every day.","Two staff members ask to be moved to another floor. The drawer is lined with lead. The tapping stops on August 1, all at once, as if somebody had answered."),
  ("1998","Daily inspections are extended to weekends and holidays.","Harold Pruitt takes over the evening check and begins saying good night to it. No reason is given in the log."),
  ("2003","The storage log is updated.","At 8:17 p.m. on October 11, the needle moves. At the same minute, a clerk in Utah notices a river. See <a href=\"case-saint-orrin.html\">Saint Orrin</a>."),
  ("2018","Inspections continue without interruption.","The employee who keeps the second key vanishes. By the time Harold Pruitt can open the drawer, it is 8:40 p.m. The bearing for 8:17 is already in the log. It is correct, and it is in pencil."),
  ("2026","The compass remains in good condition. No claim has been received.","The glass has begun to mist over in the evenings, from the inside. It clears by morning."),
 ],
 rules_title=("Lost property","Instructions for handling"),
 rules=[
  ("Claims","An item is returned only when ownership is clear. The description must match the catalog, including details that have not been published. Items without an owner are kept permanently.","Holding it","Nobody is to hold it. It would point to you for the rest of your life, and there is somebody it is supposed to be watching."),
  ("If you find something","Leave it where it is, note the location and <a href=\"report.html\">submit a report</a>. Objects can be damaged by handling, and their position may be important.","The evening check","Open the drawer at 8:17. Write down the bearing. Do not write down how it makes you feel. Close the drawer gently."),
  ("Storage","Lost property is stored in a dry, secure room and inspected daily. It is not displayed, and it cannot be viewed by visitors.","If the needle moves","Write down the time. Call Saint Orrin and ask them to count everyone. Then call Lantern Caves and ask about the line."),
 ]),
"saint-orrin":dict(
 told="A tour group was reported missing for a short time on the evening of October 11, 2003. The report was caused by a counting error at the ticket desk. All members of the party were found safe, and no one was injured.</p><p>The overlook is open during daylight. Visitors must return to their vehicles by dusk because the ground is uneven and there is no lighting.",
 found="Fourteen people walked to the overlook. Five minutes later, fifteen came back. All fifteen have families, official records and childhood photographs. None of them is lying. The overlook faced a different valley during the five minutes in question.</p><p>The Department does not know which visitor is the extra one. It is not certain that the visitor knows. The case will stay open until one of them says something, or until all of them stop coming.",
 background=[
  ("Saint Orrin Overlook is a viewing area on the rim of a dry valley in southern Utah. It has been open to visitors since the 1950s and is best known for its sunsets. A paved path of 300 feet leads from the parking area to a railing at the edge.",
   "The valley has been dry since before there was anyone to see it. There is an old story about a ferry there. The overlook is named for the saint of people who arrive late. No church has a record of him."),
  ("In 2003, evening tours were offered on weekends in the autumn. Groups were counted at the ticket desk on the way out and again when they returned.",
   "The tour had run every Saturday for six years. The guide usually counted. That evening the guide was one of the fourteen, and has never been able to say who was counting."),
 ],
 more=["The clerk confirms the total with the tour guide. The weather is clear.","Sunset was at 6:55 p.m. The path is lit by hand lamps.","The clerk writes down the time.","The clerk counts the party twice at the gate.","The box is sealed and sent for review.","The interviews are completed by midnight, and the visitors are taken back to their hotel.","New signs are installed the same week."],
 readings_title=("Party count","Party count"),readings_cols=("Time","People"),
 readings=[("7:50\u00a0p.m., ticket desk","14","14"),("8:15\u00a0p.m., on the path","14","14"),("8:17\u00a0p.m., at the railing","Not recorded","None visible"),("8:20\u00a0p.m., at the gate","Withheld","15"),("8:45\u00a0p.m., tickets","15, one counted twice","15"),("October 11, 2026",None,"15")],
 readings_note=("Note: The official size of the party is fourteen.","Note: Every count since 2003 has been fifteen. Every one of the fifteen, when asked, says that there were fourteen."),
 statement_title=("Statement of the desk clerk","Statement of the desk clerk, October 12, 2003"),
 statement=[("The desk clerk confirmed that the party was counted by hand and accepted that an error could have been made.","I have worked that desk for nine years, and I know the valley. There is no river in it. There was a river in it."),
  ("The full statement has been withheld to protect personal privacy.","I counted them twice when they came back. I smiled at every one of them, and every one of them smiled at me. I remember being glad that they had all made it."),
  ("","That is what bothers me. I got to fifteen, and it felt like the right number.")],
 since_title=("Site history since 2003","Site record since 2003"),
 since=[
  ("2003","Evening tours end, and the overlook begins to close at dusk.","Evening tours end. Personnel who stay after dark are told to face the parking lot. Most report that they can hear water."),
  ("2004","The Department begins an annual survey of past visitors.","The first annual check-in is held. All fifteen attend. They are asked for a memory from before 2003. One answer is about a cave. The interviewer forgets to write down whose it was."),
  ("2018","The annual survey is completed as usual.","Half of all living things vanish. All fifteen are still here. The odds are written in the margin of the file, without comment."),
  ("2024","The path is resurfaced, and the railing is replaced.","The new railing is delivered with a gate in it. No gate was ordered. It opens outward, over the edge. It has been welded shut twice."),
  ("2026","Winter hours begin on December 1. See <a href=\"notices.html#n-2026-17\">notice 2026-17</a>.","One visitor ties Edith Sorrel’s knot. The second valley begins to appear before sunset, with one lit window. See <a href=\"notices.html#n-2026-17\">alert 2026-17</a>."),
 ],
 rules_title=("Visiting Saint Orrin","Instructions for personnel"),
 rules=[
  ("Opening hours","The overlook opens at sunrise and closes at dusk. From December 1 to February 28 it closes at 4:30 p.m. Visitors should allow ten minutes to return to the parking area.","After sunset","Face the parking lot. If you hear a ferry bell, do not turn around. There is no charge, and it is still not worth it."),
  ("Groups","Groups of ten or more should check in at the ticket desk. The desk records the size of each party on arrival and departure, so that crews can find anyone who is overdue.","Counting","Count before and after. Include yourself. If the second number is higher, be kind to all of them. One has come a long way."),
  ("Safety","Stay behind the railing and on the paved path. The edge is unstable in places. Children should be supervised at all times.","The check-in","Held each October 11. Serve coffee. Set out fifteen chairs. Ask each guest the same questions, and do not compare the answers in front of them."),
 ]),
"staff-guidance":dict(
 told="Personnel should provide brief, clear answers and refer callers to published visitor information. Answers should be accurate, courteous and easy to understand. Personnel should not guess, speculate or discuss matters outside their own responsibilities.</p><p>This guidance applies to all offices. It covers calls, letters and conversations with visitors on site.",
 found="Interesting explanations invite further questions. Dull explanations end them. Of all explanations tested, only drainage produced no further questions.</p><p>The aim is not to be believed. It is for the listener to stop wanting to know. A caller who believes in drainage may check. A caller who is bored by it never will.",
 background=[
  ("Calls to the Department rose sharply in May 2012, after events in New York received worldwide attention. Many callers asked whether sounds, lights and closures near them were connected. The Department reviewed its answers to make sure that they were clear and consistent.",
   "For sixty years, people had wanted a reason not to believe in something. In May 2012, they stopped. Aliens had been on television. For the first time, a caller was told that it was a weather balloon and said: that is what they would say."),
  ("Five common explanations were tested with 500 callers. The results were used to prepare a one-page summary, which was sent to every office.",
   "It was suggested that the Department might simply tell the truth, since nobody would be surprised. This was tried with one caller. The caller asked eleven questions and then asked for a job. The caller works here now."),
 ],
 more=["Additional staff are assigned to answer calls.","Each explanation is given a score for clarity.","Callers are thanked for their time.","A draft is sent to all office directors for comment.","The guidance is reviewed every year."],
 readings_title=("Results of the caller survey","Results of the caller survey"),readings_cols=("Explanation","Further questions per 100 callers"),
 readings=[("Swamp gas","Withdrawn","41"),("Weather balloon","17","17"),("Bats","9","9"),("Permit backlog","3","3"),("Drainage","0","0"),("The truth",None,"1,100")],
 readings_note=("Note: One explanation was withdrawn during testing.","Note: The last result is based on one caller."),
 statement_title=("Sample answer","Sample answer, with notes"),
 statement=[("Thank you for calling. The area is closed while crews improve the drainage. Water can collect there after rain and make the path unsafe.","Thank you for calling. The area is closed while crews improve the drainage. Pause here. Sound as though there is more."),
  ("The work is on schedule. Updates are published in Notices.","There are several stages. The first concerns the culverts. Most callers will now remember something they have to do."),
  ("","If the caller asks what a culvert is, answer in full. Nobody has ever reached the end of the answer.")],
 since_title=("Changes since 2012","Changes since 2012"),
 since=[
  ("2014","The guidance is updated with advice on questions about other agencies.","The S.H.I.E.L.D. files are published. A reporter calls about our name and is told about drainage for fifty minutes. The reporter later sends a card."),
  ("2018","Personnel are reminded to be patient with callers.","For some weeks nobody calls about lights or sounds. They call to hear somebody answer. Drainage is suspended. Staff are told to talk about anything the caller likes."),
  ("2023","Regular guidance resumes.","Callers who had been away for five years ask what they missed. Most are pleased to hear that the drainage is still being worked on."),
  ("2026","The guidance is reviewed and remains in effect. No changes are needed.","Drainage is used 388 times. It has still produced no further questions. Two callers have said that they find it comforting."),
 ],
 rules_title=("Answering an inquiry","Answering an inquiry"),
 rules=[
  ("Be brief","Answer the question that was asked, in two or three sentences. Use plain words. If more information is available, tell the caller where to find it.","Be dull","If a sentence could be the first line of a novel, do not say it. Avoid the words ancient, humming, door and again."),
  ("Be accurate","Give only information that has been confirmed. If the answer is not known, say so and offer to find out.","Be accurate","Do not lie more than you have to. There is water at most of our sites. In a sense, it is always the drainage."),
  ("Be courteous","Thank the caller for getting in touch. Many are worried, and a calm answer helps. Do not rush a caller who is upset.","Be kind","Some of them really did see it. Do not laugh. Tell them that they did the right thing by calling, because they did."),
 ]),
}
def extend(time,d,R):
    """Adds the sentences in "more" to the ends of the timeline entries. {R} stands for hidden text from more_hidden."""
    if "more" not in d: return time
    assert len(d["more"])==len(time),"one entry in more for each timeline entry"
    return [(a,b+(" "+m.replace("{R}",R(d.get("more_hidden",{}).get(k,""))) if m else "")) for k,((a,b),m) in enumerate(zip(time,d["more"]))]
def rows(items): return "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a,b in items)
def background(d,v): return "" if "background" not in d else '\n    <h2>Background</h2>\n    '+" ".join(f"<p>{v(p,i)}</p>" for p,i in d["background"])
def readings(d,v):
    if "readings" not in d: return ""
    b="".join(f'<tr class="int"><th scope="row">{a}</th><td>{i}</td></tr>' if p is None else f'<tr><th scope="row">{a}</th><td>{p if p==i else v(p,i)}</td></tr>' for a,p,i in d["readings"])
    head="".join(f'<th scope="col">{c if isinstance(c,str) else v(*c)}</th>' for c in d.get("readings_cols",("Date","Depth")))
    return f'\n    <h2>{v(*d["readings_title"])}</h2>\n    <table><thead><tr>{head}</tr></thead><tbody>{b}</tbody></table>\n    <p class="meta tablenote">{v(*d["readings_note"])}</p>'
def statement(d,v):
    if "statement" not in d: return ""
    p=" ".join(f"<p>{v(a,b)}</p>" if a else f'<p class="int">{b}</p>' for a,b in d["statement"])
    return f'\n    <div class="panel memo message"><h2>{v(*d["statement_title"])}</h2>{p}</div>'
def since(d,v): return "" if "since" not in d else f'\n    <h2>{v(*d["since_title"])}</h2>\n    <ul class="rows">{rows((y,v(p,i)) for y,p,i in d["since"])}</ul>'
def rules(d,v): return "" if "rules" not in d else f'\n    <h2>{v(*d["rules_title"])}</h2>\n    <ul class="rows">{rows((v(a,c),v(b,e)) for a,b,c,e in d["rules"])}</ul>'
