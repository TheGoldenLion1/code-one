"""Longer descriptions for the office pages. Text is (public, cleared).
about: what the office is. duties: title, text. teams: name, number of people, text.
director: one more paragraph for the biography. Optional: duties_intro, steps (a procedure) and history.
Public text should be thorough: who does it, how, how often and what happens next. Team sizes must add up to the staff total."""
TEXT={
"director":dict(total=12,about=[
 ("The Office of the Director leads the Department and is its smallest office, with 12 employees. It sets policy, approves long closures and ensures that the four offices work to the same standards. The Director reports to the Secretary of the Interior.",
  "The Office of the Director is the smallest office in the Department, and the only one that is told everything. It has asked to be told less. Of its 12 employees, three have met. The others know each other by handwriting."),
 ("Decisions that affect public access are made with advice from all four offices. Field Operations reports on conditions at each site, Survey and Mapping reviews the boundaries, and Public Information prepares the notice. Most closures are reviewed once a year.",
  "No containment order is final until the Director has signed it. Orders are signed in ink, by daylight, at a desk that faces the door. The desk was turned around in 1971. Nobody has asked to turn it back."),
 ("The office also issues the <a href=\"handbook.html\">employee handbook</a>, approves the <a href=\"annual-report.html\">annual report</a> and maintains the Department’s official files, some of which date to 1947.",
  "The office also keeps the Department’s oldest files. They are read by one person at a time, and the lights are left on afterward. Readers sign in and sign out. One reader in 2019 signed out twice."),
 ],duties_intro=("The office has four main responsibilities. Each supports the work of the other offices.","The office has four standing duties. None of them may be done by the same person on the same day."),
 duties=[
 ("Policy","The office writes the rules and standards that all personnel follow, including those on safety, records and conduct. Policies are reviewed every two years and updated when conditions change. Current rules are published in the <a href=\"handbook.html\">employee handbook</a>.",
  "The office adds a rule when something has happened that a rule would have prevented. The rule is printed. The reason is not. Personnel who ask for the reason are shown the date, and most of them stop there. See the <a href=\"handbook.html\">employee handbook</a>."),
 ("Closures","Any closure longer than 30 days must be approved by the Director. The office considers visitor safety, local access and the advice of the responsible crew. Approved closures are published in <a href=\"notices.html\">Notices</a>.",
  "The Director signs every containment order. There is a second form for ending one. It was printed in 1947, in a box of five hundred. The box has not been opened."),
 ("Coordination","The office arranges regular meetings among the four offices and helps them share staff and equipment. It also settles questions about which office is responsible for a site or an object.",
  "The office makes sure that no office knows everything the others know. Each has been told that it is the exception. When two offices begin to compare notes, their lunch hours are moved."),
 ("Reporting","The office reports to the Secretary of the Interior on the Department’s work, spending and staffing. A summary is published each year in the <a href=\"annual-report.html\">annual report</a>.",
  "The office reports to the Secretary of the Interior once a year, in general terms. The meeting lasts eleven minutes. No Secretary has asked a second question. One asked the first question twice."),
 ],steps_title=("How a decision is made","How an order is signed"),steps=[
 ("Request","An office sends a written request to the Director, with a summary of conditions and a recommendation.","A request arrives. It is checked for a signature, and the signature is checked against the staff list."),
 ("Advice","The other offices are asked for comments, usually within five working days.","Each office is asked one question. None is told what the others were asked."),
 ("Review","The Director reads the request and all comments, and may ask for further information.","The Director reads the request alone. If it was written before the event it describes, it is read twice."),
 ("Decision","The Director approves the request, returns it for changes or declines it. The reason is recorded.","The Director signs or does not sign. Requests about the lower level at Lantern Caves are not signed."),
 ("Filing","The decision is added to the Department’s official files and shared with the offices concerned.","The order is filed. Every January the files are counted. The total has never gone down."),
 ],teams=[
 ("Executive staff",5,"The executive staff supports the Director, prepares papers for meetings and tracks decisions until they are complete. It is also the first point of contact for the four offices.",
  "The executive staff arranges meetings and sets out the chairs. It keeps the Director’s calendar, which has one appointment that nobody entered. It moves one day later each day."),
 ("Budget and personnel",4,"This team manages spending, payroll, leave and training. It also prepares the staffing and spending tables in the annual report.",
  "This team manages payroll for 235 employees and prints 236 pay slips. The last one is collected. The team has been told to stop asking by whom."),
 ("Central records",3,"This team maintains the Department’s official files, including policies, closure decisions and historical records. It works closely with the Reading Room.",
  "This team has asked for one file eleven times. It has kept the space on the shelf. The space is dusted weekly and has begun to look narrower."),
 ],director=("Director Amory meets with the directors of the four offices every Monday to review closures, staffing and upcoming notices.","Director Amory meets with the directors of the four offices every Monday. Six chairs are set out, at her request. The minutes list five people as present and leave a line for the sixth.")),
"field-operations":dict(total=140,about=[
 ("Field Operations is the largest office in the Department, with 140 employees working in every season. Its crews build and maintain the fences, gates, signs, roads and trails that keep visitors safe in areas affected by unusual conditions. It is one of the two offices created when the Department was established in 1947.",
  "Field Operations is the largest office in the Department, with 140 employees, counted twice daily. Most of them spend their careers at a gate, facing in. They are told why on the first day, in a room with no windows, and are given the afternoon off. Few ask to hear it again."),
 ("The office responds when a visitor, land manager or local authority reports a possible hazard. A crew travels to the site, inspects the area and decides whether it can stay open. Most inspections are completed in a single visit, and many areas reopen within a few days.",
  "When a site is reported, two crews are sent. The first goes in. The second stays on the road with the engine running and a photograph of the first. If the first crew comes back and does not match the photograph, the second crew closes the road and does not discuss it by radio."),
 ("Where a longer closure is needed, Field Operations remains responsible for the area until it reopens. This includes regular inspections, repairs to signs and fencing, and help for visitors who arrive without knowing about the closure.",
  "Once a site is closed, Field Operations stays. The longest assignment began at Cold Ferry in August 1951 and has been handed from one observer to the next ever since. Each writes a letter to the person who replaces them. The letters all say to bring a chair."),
 ],duties_intro=("The office has four main responsibilities. Each is carried out by trained crews and reviewed every year.","The office has four standing duties. Each was added after a day on which nobody had been doing it."),
 duties=[
 ("Boundaries","Crews install and maintain fencing, gates and warning signs around closed or restricted areas. Every boundary is walked at least once a day, and damage is repaired within 24 hours. Inspection results are recorded and kept for as long as the closure remains in effect.",
  "Crews walk every boundary once a day, always in the same direction. Fences face inward. The number of posts is written down each time. If there are more posts than the day before, the crew reports the number and leaves. A boundary is never measured."),
 ("Closures","An area may be closed for maintenance, severe weather, unstable ground or the protection of wildlife. The reason and the expected reopening date are posted at each entrance and listed on the <a href=\"map.html\">closures map</a>. Closures are reviewed at least once a year.",
  "The reason for a closure is chosen from the approved list before the gate is locked, and is never the most interesting one available. The real reason is written on the back of the sign, for the next crew. Two signs have been found with the back already filled in."),
 ("Visitor assistance","Crews help visitors who are lost, delayed or unable to return to their vehicles. All Department vehicles carry maps, drinking water, blankets and first aid supplies. In an emergency, visitors should always contact local emergency services first.",
  "Crews meet visitors who have been away longer than they think. Each is given water and a blanket and asked for the date, the size of the party and the color of their car. Two correct answers are enough. Nobody is told which one was wrong."),
 ("Night staffing","Some areas are staffed overnight to prevent damage and to assist anyone who arrives after closing time. Night crews work in pairs, in shifts of eight hours, and complete a written report before leaving.",
  "Night crews work in pairs, in shifts of eight hours. A shift that feels shorter or longer is written down and is paid as eight. Personnel may read on duty, but not aloud. In 1983 a crew at Harrow Basin read aloud, and something waited for the next chapter."),
 ],steps_title=("How an area is closed","How a site is contained"),steps=[
 ("Report","A possible hazard is reported by a visitor, land manager or local authority. Anyone may <a href=\"report.html\">submit a report</a>.","A report arrives. Most are ordinary. The ones that are not tend to be short and very polite."),
 ("Inspection","A crew visits the area, usually within two days, and records conditions on site.","A crew is on the road within the hour. It records what is there, once, and does not go back to check."),
 ("Decision","The crew leader recommends whether the area should stay open, be restricted or be closed. The Office of the Director approves any closure longer than 30 days.","The crew leader decides whether the thing can be moved. If it can, Recovery and Collections is called. If it cannot, the crew is asked how they feel about the area, and whether they would like to live nearby."),
 ("Notice","Signs are posted at every entrance, and a <a href=\"notices.html\">public notice</a> is issued.","Signs are posted and a reason is given. Visitors who have already seen something are thanked and told about the drainage."),
 ("Review","The area is inspected regularly and reopens as soon as conditions allow.","The site is watched until it stops. None has stopped."),
 ],teams=[
 ("Site crews",84,"Site crews staff the gates and inspect boundaries at closed and restricted areas. They are assigned to one location for 90 days at a time and are often the first Department personnel a visitor will meet.","Site crews staff the gates. They are rotated every ninety days, or sooner if they begin to agree with the site. Before going home, each is asked to describe the place. If the description is affectionate, they are given a desk."),
 ("Roads and trails",31,"This team repairs roads, footpaths, railings, bridges and drains. It also clears fallen trees and snow so that open areas remain accessible throughout the year.","This team carries out real trail maintenance. Somebody has to, or the explanation stops working. It has won two awards for drainage from people who did not know."),
 ("Visitor assistance",25,"This team answers questions on site, keeps visitor counts and helps people return safely. Its members are trained in first aid, navigation and customer service.","This team counts visitors in and counts them out. A lower number is an emergency. A higher number is handled quietly, in the parking lot, with hot drinks."),
 ],director=("Colleagues describe Director Dufresne as patient and difficult to surprise. The Director still carries a ranger’s notebook on every visit and reads each crew’s reports personally.","Director Dufresne has asked to be at the Harrow Basin fence on March 9, 2027. The request was one sentence long. Director Amory has not replied."),
 history=[
 ("1947","Field Operations is created with five employees. Its first task is to inspect remote land in the western states and recommend which areas need fencing, signs or regular visits.","Five of the Department’s first nine employees are assigned to the field. They are given a truck, a list of 31 pages and no instructions."),
 ("1953","Marked trails are introduced in every managed area, with standard signs and distances. Visitors are asked to stay on them at all times.","A crew follows a trail that is not on the map and returns by one that was not there before. Marked trails become a requirement."),
 ("1974","Closed areas are staffed around the clock for the first time, beginning with Lantern Caves in New Mexico. Night crews are trained and scheduled in pairs.","Two people are assigned to watch a line at Lantern Caves until its owner comes back. The assignment has not ended."),
 ("2003","Visitor counts become part of every shift. Crews record the number of people entering and leaving each area, which helps them find anyone who is overdue.","A party of fourteen returns as fifteen. Crews begin counting everyone, including themselves."),
 ("2018","Crews work longer shifts and cover more ground because of reduced staffing. All closures remain in effect, and regular schedules resume in 2023.","Half of the crews vanish at their posts. No gate is left open. Several were locked by people who were no longer there."),
 ]),
"recovery-and-collections":dict(total=38,about=[
 ("Recovery and Collections cares for 419 objects found on public land. They range from survey tools and clothing to furniture and clocks. Most were reported by visitors, and most are in good condition. The office was established in 1952 and has 38 employees.",
  "Recovery and Collections holds 419 objects, or 420, depending on the day. They range from survey tools to furniture. Most are in better condition than when they were found. A few are in better condition than when they were made."),
 ("Each object is cataloged, numbered and stored in its own room at a steady temperature. Rooms are inspected daily, and the condition of each object is recorded. Objects are repaired only when damage could become worse.",
  "Each object has a number and a room. The floors are dusted with flour every evening and checked every morning. They are usually undisturbed. When they are not, the marks are measured, swept up and compared with the shoes of everyone on duty."),
 ("The collection is not open to visitors. Many of the objects are fragile, and some are still being studied. Short descriptions of selected objects are provided on this page.",
  "The collection is kept in several places. Only two people know all of them, and they have never been introduced. They exchange holiday cards through this office. The cards are opened first."),
 ],duties_intro=("The office has four main responsibilities, from collecting an object to deciding who it belongs to.","The office has four standing duties. All of them are carried out in the presence of a second person."),
 duties=[
 ("Retrieval","Trained personnel collect objects reported by visitors, land managers and other agencies. Each object is photographed where it was found, wrapped and transported in a padded crate. The location is recorded so that it can be studied later.",
  "Two people are sent for each object. One carries it. The other watches the person carrying it. They swap every ten minutes, even on stairs. Conversation is encouraged, as long as the object is not included."),
 ("Storage","Objects are kept in locked rooms that protect them from damp, light and heat. Temperature and humidity are checked daily. No two objects are kept in the same room, which prevents accidental damage.",
  "Each object has its own room, with a lock on the outside. Three rooms also have a lock on the inside. We did not install those. They are tested once a month, by knocking, and have been found to work."),
 ("Catalog","Every object is described, measured, numbered and photographed. The catalog records where it was found, who reported it and any repairs. Entries are checked against the collection once a year.",
  "Every object is described and numbered. Photographs are taken once, because a second photograph is never the same. The catalog is checked once a year, by someone who has not read it before."),
 ("Lost property","The office reviews claims from people who believe that an object is theirs. Claims are compared with the catalog and with records from the site. Objects are returned when ownership is clear.",
  "Anyone who claims an object is interviewed. No claim has been genuine. Two people have described objects we had not found yet. Both were correct in every detail. One of them apologized."),
 ],steps_title=("How an object is collected","How an item is contained"),steps=[
 ("Report","A visitor or land manager reports an object. Visitors are asked to leave it where it is.","A report arrives. The witness is asked whether they touched it, and then whether it touched them."),
 ("Assessment","Personnel visit the site, examine the object and decide whether it should be moved.","Two people observe the item for one hour without speaking. If both describe the same item, work continues."),
 ("Transport","The object is packed in a padded crate and taken to storage by road.","The crate is weighed at departure and at arrival. A difference of up to two pounds is acceptable."),
 ("Cataloging","The object is given a number, described and photographed.","The item is given a number. If anyone has already given it a name, they are moved to another project."),
 ("Storage","The object is placed in its own room and inspected every day.","The item is placed in its own room, facing the wall. In the morning, someone checks which way it is facing."),
 ],teams=[
 ("Retrieval",12,"The retrieval team travels across the country to collect objects and prepare them for storage. Its members are trained in packing, lifting and the care of fragile materials. The team collected seven objects in 2026.",
  "The retrieval team collected seven objects this year. It always brings one more crate than it needs. On two occasions the extra crate has come back heavier."),
 ("Storage",21,"The storage team inspects rooms, maintains equipment and monitors temperature and humidity. At least two members are on duty at all times, including weekends and holidays.",
  "The storage team inspects rooms and walks between them. It does not run. No two members hold the same key, and no member is told what the other keys open. All of them have asked about the same door."),
 ("Catalog and lost property",5,"This team keeps the catalog up to date and answers claims. It also assists researchers from other agencies.",
  "This team keeps the catalog. The most recent entry is not in anyone’s handwriting. It describes a room, in detail, that has not been built. The measurements have been passed to nobody."),
 ],director=("Director Pruitt still inspects part of the collection in person each morning and has introduced daily condition reports for every object.","Director Pruitt says good morning at every door. It is not a requirement. Nobody has suggested stopping, and new staff are told not to answer on behalf of the rooms."),
 history=[
 ("1952","The office is established, and the Department’s first secure storage facility opens. Early objects are recorded by hand on index cards.","Two items are left in one room overnight. In the morning there is one room fewer. The office is formed that week."),
 ("1961","The first detailed catalog is completed. Every object is measured, described and given a condition report that can be compared from year to year.","A framed photograph is recovered. It shows the staff of this office. Nobody recognizes them until 2019."),
 ("1988","All objects are renumbered under a single system that is still in use today. The first two digits show the year in which an object was recovered.","A brass compass arrives from Nevada. The person who packs it is told to keep it level. It keeps itself level."),
 ("1998","Harold Pruitt is appointed Director. Daily inspections are extended to weekends and holidays.","Harold Pruitt is appointed Director and stops taking weekends. The rooms become noticeably quieter."),
 ("2012","The office assists with cleanup work in New York at the request of another agency. One item is identified as Department property and returned to storage.","A door is collected from under a street in New York. It is stored upright. It is the only item that is knocked on from the other side. See <a href=\"interagency.html#new-york\">interagency letters</a>."),
 ]),
"survey-and-mapping":dict(total=26,about=[
 ("Survey and Mapping produces the maps used by visitors, land managers and other agencies. It is one of the two offices created when the Department was established in 1947, and its 26 employees work in the field and at the drawing table.",
  "Survey and Mapping produces two sets of maps. The public set shows where to walk. The other set is kept in a locked cabinet and redrawn every month, because the places on it do not hold still. The cabinet was measured once. It is not measured now."),
 ("Field crews check trails, roads, rivers and boundaries and record any change since the last survey. Changes are usually caused by weather, erosion or construction. Updated maps are issued once the new measurements have been checked.",
  "Field crews check trails, roads, rivers and boundaries. When a place has changed, they record it once and leave. They do not go back to make sure. The last person who went back to make sure is the Director of this office."),
 ("The office also keeps survey records dating to 1947. Field notes, charts and photographs show how public land has changed over time and help crews plan new surveys.",
  "The office also keeps survey records dating to 1947. Several describe places that nobody had surveyed yet. Those are the most accurate. New crews are asked to compare their work with them and to say nothing if it matches."),
 ],duties_intro=("The office has four main responsibilities. Together they keep the Department’s maps accurate and up to date.","The office has four standing duties. All are carried out in pairs, including the ones that need only one person."),
 duties=[
 ("Land surveys","Crews measure boundaries, trails and elevation on federal land using standard survey equipment. Each site is surveyed on a regular schedule. Results are checked by a second surveyor before they are used on a map.",
  "Crews measure only what is known to stay the same size. The list is shorter each year. Last spring a parking lot was removed from it. The parking lot had been on the list since 1956 and had never given any trouble."),
 ("Visitor maps","The office checks maps for accuracy and reissues them as needed. Visitor maps show open trails, parking, viewpoints and closed areas. The most recent information is always on the <a href=\"map.html\">closures map</a>.",
  "The office checks maps for anything a visitor might walk toward, and removes it. What remains is accurate. If a removed feature reappears on a printed map, the whole edition is recalled and described as a problem with the ink."),
 ("Historical records","Staff preserve field notes, charts and photographs in a climate-controlled archive. Older notes are copied by hand to protect the originals. Selected records are released in the <a href=\"records.html\">Reading Room</a>.",
  "Staff copy old field notes by hand. When a note changes after it has been copied, both versions are left on Edith’s desk. One of them is gone by morning. It is always the wrong one."),
 ("Scheduling","Survey crews are assigned by season and region. The schedule allows for weather, wildlife and road conditions, and is posted every Monday.",
  "The duty roster is posted every Monday. E. Sorrel is to remain on it. Her shifts come back marked as worked, in pencil, with the weather noted. It is not the weather here."),
 ],steps_title=("How a map is revised","How a map is corrected"),steps=[
 ("Request","A visitor, land manager or crew reports that a map does not match conditions on the ground.","Someone reports that the map is wrong. The map is usually right. The place has moved."),
 ("Survey","A crew visits the site and records new measurements.","A pair is sent to measure it, once. They are given one tape, one pencil and a time to be back."),
 ("Check","A second surveyor reviews the results and compares them with earlier records.","The result is compared with the archive. If the archive already has it, the pair is given the rest of the week off."),
 ("Drawing","The map is corrected and prepared for printing.","Two maps are drawn. The first leaves something out. The second shows what it was."),
 ("Release","The new map is published, and earlier copies are withdrawn.","The first map is published. The second is locked in the cabinet, face down."),
 ],teams=[
 ("Field surveys",11,"Field surveyors visit sites and record measurements. They work outdoors in all seasons and carry equipment for navigation, communication and first aid. Every surveyor completes a year of supervised training.",
  "Field surveyors work in pairs. The eleventh is paired with E. Sorrel, and has no complaints. Asked to describe their partner, the eleventh surveyor said that she walks slightly ahead."),
 ("Map production",9,"This team draws, checks and prints maps for visitors and for other offices. It also prepares the signs and trail diagrams posted at each site.",
  "This team draws the maps. Then it draws the other maps. Its members sign a paper promising not to visit anywhere they have drawn. Two have asked whether that includes dreams."),
 ("Historical records",6,"This team maintains the survey archive, answers questions from researchers and copies fragile documents.",
  "This team maintains the archive and sharpens the pencils. Six are left out each evening. The number used is recorded, and has been rising since December 14."),
 ],director=("Acting Director Bexley is also responsible for training new surveyors and teaches the first week of each course in person.","From 2018 to 2023, neither of them was in the building. The office did not miss a deadline. The coffee order did not change either."),
 history=[
 ("1947","The office is created and begins mapping remote land in the western states. Many of these areas had not been surveyed in more than fifty years.","The office is given a list of places that do not match their maps. It is asked to correct the maps."),
 ("1962","Crews complete an acoustic survey of Harrow Basin, Wyoming, using six microphones over nine nights. The results are used to study wind conditions.","Edith Sorrel leads a survey of Harrow Basin. The crew comes home with six tapes and stops using names. See the <a href=\"case-harrow-basin.html\">case file</a>."),
 ("1974","Survey standards are revised. Crews begin working in pairs, and single measurements become standard practice.","Edith Sorrel goes down alone at Lantern Caves for one last reading. She has not yet handed it in. See the <a href=\"case-lantern-caves.html\">case file</a>."),
 ("1991","Walter Bexley is appointed Acting Director. Work begins on converting the oldest field notes to digital records and protecting the paper originals.","Walter Bexley is appointed Acting Director until she returns. Three pages of her notes are found. They are dated after she left."),
 ("2023","Regular survey schedules resume after a period of reduced staffing. Reports from the previous five years are reviewed and added to the archive.","Five years of finished surveys are found in the correct drawers. They are in pencil. Bexley has corrected nothing."),
 ]),
"public-information":dict(total=19,about=[
 ("Public Information answers questions from visitors, the press and elected officials. It also publishes notices, prepares the annual report and maintains the <a href=\"records.html\">Reading Room</a>. The office opened in 1951 and has 19 employees.",
  "Public Information is the reason most people have never heard of the Department. It does not lie more than it needs to. It makes true things sound tiring. All 19 employees have been told that they have a restful manner."),
 ("In 2026, the Department received 1,204 reports from the public. Every report was read by a member of staff, passed to the correct office and given a response. Most concerned lights, sounds or animals and had an ordinary explanation.",
  "In 2026, the office answered 1,204 reports. The average caller loses interest after forty seconds. The record is nine. It was achieved with a sentence about permits, which is now kept in a safe."),
 ("The office also reviews older records and releases those of general interest. Personal details are removed before publication. Eight records are now available, and others are under review.",
  "The office also reads every record before it is released and takes out whatever would make a person curious. Eight are now available. We remember approving six. The other two were already stamped when they reached us."),
 ],duties_intro=("The office has five main responsibilities. All of them aim to give the public clear and timely information.","The office has five standing duties. Success is measured in questions not asked."),
 duties=[
 ("Visitor questions","Staff answer questions about closures, access and safety. Answers are checked with the responsible office before they are given. The most common questions are listed under <a href=\"about.html#questions\">frequently asked questions</a>.",
  "Staff answer questions before concern becomes curiosity. New personnel practice on each other for a month. Training is complete when a trainee can describe a fire and leave the listener wondering about the parking."),
 ("Press statements","The office prepares statements for news organizations once information has been confirmed. Statements describe what is known, what the Department is doing and when an update can be expected.",
  "Statements are written before the incident where possible. A supply is kept for each season. In August, two statements were issued for incidents that had not happened. One of them still has not."),
 ("Notices","Closures, changes to visiting hours and other updates are published in <a href=\"notices.html\">Notices</a>. Each notice gives the area affected, the dates and the approving official. The office published 20 notices in 2026.",
  "Every notice is written twice and given one number. The dull version is published. The other is an internal alert. The wrong one was sent out once, in full. The public took it as a joke and asked for more."),
 ("Records review","Reviewers read each record and remove personal details before release. A second reviewer checks the result. Released records can be read in the <a href=\"records.html\">Reading Room</a>.",
  "Reviewers remove the interesting parts. A second reviewer reads what is left. If the second reviewer finishes it, more is removed. Reviewers who become interested are moved to parking permits."),
 ("Records requests","Requests for records are reviewed in the order received. The office checks whether the record exists, whether it can be released and which details must be withheld. See <a href=\"records-requests.html\">Records Requests</a>.",
  "Requests are reviewed in the order received, including those received before the record exists. Such requests are filed and answered when the record arrives. The longest wait so far has been thirty-one years. The person was not surprised."),
 ],steps_title=("How a report is answered","How a report is closed"),steps=[
 ("Receipt","The report is given a number and read by a member of staff.","The report is given a number and read aloud, once, in a dull voice. If it is still interesting, it is real."),
 ("Referral","The report is passed to the office best placed to look into it.","Real reports go to Field Operations at once. The rest are ordinary, and are enjoyed."),
 ("Explanation","Staff confirm the most likely cause with the responsible office.","An explanation is chosen from the approved list. It should be slightly more boring than the witness."),
 ("Response","The visitor receives a clear and courteous answer.","The witness receives the explanation and thanks us. Staff wait for a second question. There should not be one."),
 ("Records","The report is filed and counted in the <a href=\"annual-report.html\">annual report</a>.","The report is filed. If the same person writes again, the drainage is described in more detail."),
 ],teams=[
 ("Visitor inquiries",9,"This team responds to questions and reports from the public. Staff are trained in customer service, plain language and visitor safety. Responses are reviewed regularly for accuracy and tone.",
  "This team responds to reports. Its members are chosen for their voices, which nobody can describe afterward. Several have been asked to record announcements for train stations, and have been told to decline."),
 ("Press office",4,"The press office works with news organizations and prepares statements and background information. It also follows news coverage and corrects errors.",
  "The press office works with reporters. Reporters rarely call twice. One has called every week since 1994 and is believed to be lonely. The office has grown fond of the calls and keeps it to drainage."),
 ("Records review",6,"This team prepares records for the Reading Room and assists with records requests. It also advises other offices on how to protect personal information.",
  "This team prepares records for the Reading Room. It orders ink by the drum. New reviewers practice on the lunch menu, which has been withheld in full since March."),
 ],director=("Director Whitlock replies to a number of letters personally each week and reads every notice before it is published.","When Director Whitlock is away, somebody sits beside the second telephone. They are asked to be kind if it rings, and to have the date ready."),
 history=[
 ("1951","The office opens in response to growing visitor interest and publishes the Department’s first notices and flight advisories.","The office is formed in one afternoon to explain something above Alaska. The first explanation is a weather balloon. It is used unchanged for eleven years."),
 ("2003","June Whitlock is appointed Director. Visitor count information is added to notices for scenic overlooks.","June Whitlock is appointed Director. Eleven days later, fourteen people become fifteen. The new telephone is delivered the same week. Nobody ordered it."),
 ("2012","New guidance is issued on answering public inquiries, after a sharp rise in calls. See the <a href=\"case-staff-guidance.html\">guidance</a>.","After New York, people will believe almost anything. Five explanations are tested. Drainage wins. Swamp gas is thanked and retired."),
 ("2014","The Reading Room is expanded, and a review of historical records begins. Summaries are rewritten in plain language to make them easier to read.","The S.H.I.E.L.D. files are published. The Department is described as not worth infiltrating. The page is framed. See <a href=\"interagency.html#leak\">interagency letters</a>."),
 ("2026","Two records are added to the Reading Room, bringing the total to eight. The 2026 annual report is published in December.","Two records are released by nobody. The second telephone rings for the seventh time. The office answers on the first ring, for the first time."),
 ]),
}
def intro(slug,v):
    d=TEXT[slug].get("duties_intro"); return f"<p>{v(*d)}</p>\n      " if d else ""
def steps(slug,v):
    d=TEXT[slug]
    if "steps" not in d: return ""
    return f'\n      <h2>{v(*d["steps_title"])}</h2>\n      <ol class="rows">'+"".join(f"<li><h3>{k}. {t}</h3><p>{v(p,i)}</p></li>" for k,(t,p,i) in enumerate(d["steps"],1))+"</ol>"
def history(slug,v):
    d=TEXT[slug]
    if "history" not in d: return ""
    return '\n      <h2>History of the office</h2>\n      <ul class="rows">'+"".join(f"<li><h3>{y}</h3><p>{v(p,i)}</p></li>" for y,p,i in d["history"])+"</ul>"
def about(slug,v):
    return "<h2>About this office</h2>\n      "+"".join(f"<p>{v(p,i)}</p>" for p,i in TEXT[slug]["about"])
def duties(slug,v):
    return "".join(f"<li><h3>{t}</h3><p>{v(p,i)}</p></li>" for t,p,i in TEXT[slug]["duties"])
def teams(slug,v,staff):
    d=TEXT[slug]; n=sum(t[1] for t in d["teams"])
    assert n==d["total"] and staff.count(f">{n} employees")==1,(slug,"teams must add up to the staff total")
    def count(name,k):
        return v(f"{k} people",f"{k} people, plus one") if (slug,name)==("survey-and-mapping","Field surveys") else f"{k} people"
    return '<h2>Teams</h2>\n      <ul class="rows exhibits">'+"".join(f'<li><h3>{t}<span class="meta">{count(t,k)}</span></h3><p>{v(p,i)}</p></li>' for t,k,p,i in d["teams"])+"</ul>"
