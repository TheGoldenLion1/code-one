"""The longer text of the 2026 annual report. Pairs are (public, cleared). The numbers are in annual.py."""
MESSAGE=[
("I am pleased to report another year in which nothing of note occurred. The Department answered every report it received and kept every closed area closed.","The tables in this report do not add up. I have checked them three times. They are each off by one, and they were off by one last year."),
("Most of our work in 2026 was routine. Crews repaired fences, cleared trails and replaced signs. Staff answered questions, updated maps and looked after the objects in our care. Work of this kind is easy to overlook, and that is usually a sign that it has been done well.","I used to think that it was a mistake in the arithmetic. I now think that the arithmetic is correct and that we have been counting the wrong thing. There is one more of us than there should be. There always has been."),
("One project was not finished on time. Maintenance at Harrow Basin has taken longer than planned, and the area will stay closed until the end of March. I am sorry for the inconvenience to visitors and to our neighbors in Wyoming.","Harrow Basin will reach zero on March 9. I do not know what happens then. I would rather write that here than have you hear it in a corridor."),
("I thank our personnel for work that most people will never hear about.","Please stop correcting the totals. I would like to see what happens if she is counted."),
]
MONTHS=[
("January","Central records completes its yearly count of the Department’s files. Crews clear fallen branches from trails and access roads after winter storms.","The files are counted by two people who do not speak until they have finished. There is one more than was signed for. It is a thin one."),
("February","Survey crews check boundary markers at managed areas. All are in good condition, and no changes to published maps are needed.","Every boundary marker was exactly where we left it. Survey and Mapping recorded this as unusual."),
("March","Harrow Basin is closed for trail maintenance. Fences and gates are repaired at Section 40 before the grazing season.","The hum at Harrow Basin resumes on March 9 after sixty-three years. A neighbor calls to say how much they had missed it."),
("April","Grazing begins on Section 40. The land remains open to visitors, who are asked to close each gate behind them.","All sixty cattle stand facing the middle of the field. The leaseholder says that they look as though they are waiting for somebody."),
("May","The closure of the lower level at Lantern Caves is renewed for a further year to protect roosting bats.","Edith’s line is tight for the fifty-second year. The cup of tea left at the gate is found empty. It has been rinsed."),
("June","Summer tours of Lantern Caves begin on June 15. Groups are limited to twelve visitors, and tours leave every hour.","Tours begin two weeks after the lower level deepened by four inches because of a telephone. All phones are now collected before the shaft."),
("July","Visitor numbers are at their highest. Additional staff are posted at trailheads to hand out maps and answer questions.","Two alerts are written. Neither can be given a dull explanation, and neither is published. One of them concerns a parade."),
("August","The flight restriction at Cold Ferry is renewed for a further year to protect nesting birds.","Two cables tie themselves at Cold Ferry, seventy-five years late. The pie arrives on time."),
("September","Tours of Lantern Caves end for the season. Landing hours are published for Station Island, where autumn fog is common.","Station Island arrives four minutes late. It had stopped to let something past. We have not been told what."),
("October","The annual visitor survey is completed at Saint Orrin. The station grounds at Pell Harbor pass their yearly inspection.","One of fifteen visitors ties a knot, and the interviewer cannot say which. A second set of footprints goes up the stairs at Pell Harbor. An inspector returns from Bitter Fork Trail two days after lunch."),
("November","Winter hours are announced for Saint Orrin Overlook because of reduced daylight. Crews prepare roads and gates for snow.","The other valley at Saint Orrin now appears before sunset. A car is left at Marrow Swamp. It is too early to say who by."),
("December","Three records are added to the Reading Room. The Harrow Basin closure is extended through March 31, 2027.","The voice at Harrow Basin begins to count. Three records are released by nobody. The second telephone rings for the seventh time."),
]
# goal, result, detail
GOALS=[
("Respond to every report from the public",("Met","Met"),("All 1,204 reports received a response.","1,204 reports were received and 1,205 were answered. This has been counted as exceeding the goal.")),
("Keep closed areas closed",("Met","Met"),("No unauthorized visits were recorded at any closed area.","Nobody went in. At Lantern Caves, somebody has still not come out.")),
("Inspect stored objects every day",("Met","Met"),("Objects in secure storage were inspected each day, including weekends and holidays.","Each object was looked at once a day. Harold Pruitt believes that this is good for them. Several have begun to look back.")),
("Release additional records",("Met","Met by somebody"),("Three case files were added to the Reading Room, for a total of nine.","Three case files were released. We are proud of the result and would like to know whose it is.")),
("Complete maintenance at Harrow Basin",("Not met","Not ours to meet"),("Work was delayed by winter weather. A new completion date will be set in March.","It will be complete on March 9. We are not the ones completing it.")),
]
INTRO=dict(
staff=[("The Department had 235 employees at the end of the year. Most work in the field, where they staff gates, inspect fences and speak with visitors. Vacancies were filled from within the federal service. The table shows the five offices that were open in 2026. Two more will open in January 2027.","The Department has 235 employees. If each office is asked how many people it has, and the answers are added together, there are 236. Every office is certain that it has counted correctly. Two more offices open in January, and will be certain as well. Survey and Mapping is the most certain.")],
reports=[("Members of the public can report anything unusual that they see or hear on federal land. Reports are sorted by type, read by a member of staff and passed to the correct office. Lights and sounds made up more than half of all reports.","A report is counted when somebody notices something and tells us. Things that were noticed by nobody are not counted. We suspect that this is the larger number.")],
explanations=[("Each report is compared with weather records, maintenance schedules and wildlife surveys to find the most likely cause. The visitor is then sent a reply. Drainage was the most common cause for the third year in a row.","An explanation has to be true somewhere, dull everywhere and short enough to repeat to a neighbor. Drainage came first for the third year in a row. Nobody has ever asked a second question about drainage.")],
collections=[("Recovery and Collections cares for objects of historical interest found on federal land. Everyday lost property, such as hats and keys, is returned directly to visitors and is not included in these figures.","These are the objects that we could move. Nothing was returned to an owner this year. One owner did write to us, in July. We were asked to keep it, and to be careful.")],
spending=[("The Department’s budget is approved each year as part of the budget of the U.S. Department of the Interior. The table shows how it was used. Fences, signs, roads and trails accounted for more than half of all spending.","The budget was approved in full without a question. Fencing is the largest item again. People assume that this is a cover for something. It is fencing. We have a great deal to fence.")],
)
# descriptions of each table row, by table id and label
ROWS={
"Office of the Director":("Policy, budget and official files","Decides what is never mentioned again"),
"Field Operations":("Rangers, site crews and safety","Stands at the gates"),
"Recovery and Collections":("Retrieval, storage and conservation","Says good night to each room"),
"Survey and Mapping":("Surveys, maps and boundary records","Twenty-six people, plus one"),
"Public Information":("Inquiries, notices and records","Explains it"),
"Unexplained lights":("Seen in the sky, on water or among trees","About forty of these were ours"),
"Unusual sounds":("Humming, knocking or voices","The usual ones, and one that asked for a glass of water"),
"Animals":("Unusual size, behavior or location","Most were animals"),
"Objects":("Items found or seen on public land","Seven were collected. The rest had moved"),
"Differences in elapsed time":("Clocks or travel times that do not match","In total, visitors lost nineteen days and gained two"),
"Telephone calls":("","The telephone is not connected"),
"Drainage":("Water moving below ground or through pipes","Used for sounds, smells and most of Kansas"),
"Wildlife":("Birds, bison, bats and other animals","The bison have been very patient"),
"Trail maintenance":("Equipment, lights and crews at work","Moving one cone counts as maintenance"),
"Weather":("Fog, lightning, wind and frost","Only used when there was some"),
"Reflected light":("Glass, water, metal and headlights","Not to be used underground. This was tried once"),
"Clerical error":("Records or signs that needed correction","Used when the witness is right"),
"In storage on January 1":("Carried forward from 2025","As counted. See the note below"),
"Recovered during the year":("Collected from seven states","Seven. We are quite sure about the seven"),
"Returned to owners":("No claims were received","One declined"),
"Fencing and signs":("Materials, repairs and replacement","To keep people out. Mostly people"),
"Road and trail maintenance":("Access roads, boardwalks and drainage","Drainage that exists, for the benefit of drainage that does not"),
"Secure storage":("Heating, lighting and inspection","One room for each object, and one chair for anyone who sits with them"),
"Surveys and maps":("Fieldwork, equipment and printing","Every map is paid for twice"),
"Public information":("Replies, notices and the Reading Room","Eight percent of the budget makes the rest of it uninteresting"),
"Administration":("Payroll, training and travel","Includes one pay slip that is collected by hand"),
"Survey line and pencils":("","300 feet of line, although nobody has asked for more. The pencils are used up"),
}
# month, state, object (public, cleared), detail. There must be as many as "Recovered during the year".
RECOVERED=[
("January","Idaho","Wooden chair","Found in woodland beside a trail. In good condition, with minor wear to one leg.","It was facing a tree. It had been there long enough for the tree to grow around where somebody’s knees would be."),
("February","Arizona","Pocket watch","Found at a picnic area. It is silver and has no engraving. It keeps good time.","It keeps excellent time. It is not ours. It gains a day every week and has already had its Christmas."),
("April","Virginia","Garden gate","Found standing in a field. The fence that it belonged to is thought to have been removed.","There was never a fence. The crew walked around it, and one of them walked through it. That employee is well, and talks about the orchard."),
("June","Montana","Rowing boat","Found in dry grassland, about forty miles from the nearest lake. Believed to have fallen from a trailer.","The oars were wet. There was a packed lunch under the seat, made that morning. Enough for two."),
("July","Ohio","Metal mailbox","Found beside a road that is no longer in use. It was empty apart from old mail.","It held one letter, addressed to the retrieval team by name. It named all twelve people. One of them did not join until August."),
("September","Oregon","Winter coat","Found on a fence post. Cleaned, repaired and placed in storage. No name was found inside.","It fits everybody who has tried it on. Staff have been told to stop trying it on. It has been a different length each time."),
("November","Vermont","Upright piano","Found beside a frozen pond. It is being dried slowly to protect the wood.","It was not beside the pond. It was in the middle, on ice one inch thick, and it was in tune. The ice gave way when we had carried it to the bank."),
]
EXTRA=("December","No state recorded","The eighth","","There is an eighth. It has a number, a label and a room of its own. The label is in pencil. The room locks from the inside, and has been locked.")
# label, 2025, 2026
COMPARE=[("Reports received","1,187","1,204"),("Records requests","151","164"),("Public notices","17","22"),("Case files available","6","9"),("Objects in storage","412","419"),("Employees","234","235")]
COMPARE_TEXT=("Demand for the Department’s services rose slightly in 2026. The increase in records requests followed the renewal of several long-running closures. The number of employees rose by one, following the appointment of an additional ranger in Field Operations.","Everything went up. The Department does not advertise, so people must be finding out for themselves. The new employee is a ranger, who was told the truth on the first day, nodded and asked where the kettle was.")
COMPARE_NOTE=("Note: Figures for 2025 are taken from last year’s report.","Note: Last year’s figures were also off by one. If a new person were missing from the count each year, we would be off by two by now. We are still off by one. It is the same one.")
AHEAD=[
("January","Two new offices, <a href=\"office-visitor-services.html\">Visitor Services</a> and <a href=\"office-facilities-and-grounds.html\">Facilities and Grounds</a>, will open on January 4. Staff will move from existing offices, and the total will not change.","Two new offices will open on January 4. One is for the people who came back. The other is for the building, which has been told and seems pleased."),
("March","The Harrow Basin closure will be reviewed. A notice will be issued when a reopening date has been set.","The countdown at Harrow Basin reaches zero on March 9. All offices will be staffed. Bring a coat and something to eat."),
("April","Crews will finish replacing about 200 feet of boardwalk at Marrow Swamp.","The boardwalk will be finished. The new section has been built slightly wider, for two people walking side by side. Nobody requested this."),
("May","The lower level closure at Lantern Caves will be reviewed, as it is every year.","Tea will be left at the gate on May 10. The watch crew has asked whether it should be two cups."),
("June","Summer tours of the upper galleries at Lantern Caves will resume.","Summer tours will resume. Guides will continue to count the group three times."),
("October","The station grounds at Pell Harbor will be inspected, and the annual visitor survey will be carried out at Saint Orrin.","Fifteen people will be asked to tie a knot. This time <a href=\"office-visitor-services.html\">Visitor Services</a> will ask, and will not mind who it is."),
]
AHEAD_NOTE=("Dates may change because of weather or staffing. Updates are published in <a href=\"notices.html\">Notices</a>.","A draft of the 2027 report is already in the archive. It is one page long. Nobody in this office has started it. The tables add up.")
METHOD=[
("Collection","Each office sends its figures to Public Information in the first week of December. Figures are taken from daily logs, inspection records and payroll.","Each office sends in its figures. None of the offices is told what the others have said. This was introduced to prevent mistakes and has instead ruled them out."),
("Checking","A member of staff who did not prepare the figures checks each table. Differences are discussed with the office concerned and corrected before publication.","Every table is checked three times by three people. They get three answers. The average is off by one."),
("Counting objects","Stored objects are counted by hand on one day in December. Two people count separately and compare their totals.","Two people count the rooms from opposite ends of the building. Both get 420. They have each met somebody in the middle, and each assumed that it was the other."),
("Approval","The report is approved by the Director and added to the Reading Room before the end of the year.","The Director reads it alone. This year she approved it on the first reading, asked for the pencil column to be left in, and asked how it ends."),
]
REQUESTS=[
("The Department received 164 requests for records and responded to all of them. In 71 cases no matching record was found, 58 records are being reviewed for release, 34 could not be released and one was referred to the Director.","The Department received 164 requests for records and denied 163. The last one is for a file on Edith Sorrel, in her handwriting. It has been with the Director since it arrived."),
("Most requests concerned trail closures, old maps and the history of particular sites. See <a href='records-requests.html'>Records Requests</a> for how a request is reviewed and what can be released.","The request describes the file correctly, including the number of pages. She is entitled to an answer, and nobody has been willing to draft one. See <a href='records-requests.html'>Records Requests</a>."),
]
