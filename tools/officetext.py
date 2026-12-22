"""Longer descriptions for the office pages. Text is (public, cleared).
about: what the office is. duties: title, text. teams: name, number of people, text.
director: one more paragraph for the biography. Optional: duties_intro, steps (a procedure) and history.
Public text should be thorough: who does it, how, how often and what happens next. Team sizes must add up to the staff total."""
TEXT={
"director":dict(total=12,about=[
 ("The Office of the Director is the smallest office in the Department. It sets policy, approves closures and ensures that the four offices work to the same standards.","The Office of the Director is the smallest office in the Department, and the only one that is told everything. It has asked to be told less."),
 ("Decisions that affect public access are made with advice from all four offices. Most closures are reviewed once a year.","No containment order is final until the Director has signed it. Orders are signed at a desk that faces the door. The desk was turned around in 1971."),
 ("The office also issues the <a href=\"handbook.html\">employee handbook</a> and approves the <a href=\"annual-report.html\">annual report</a>.","The office also keeps the Department’s oldest files. They are read by one person at a time, and the lights are left on afterward."),
 ],duties=[
 ("Policy","Sets the rules and standards used by all four offices.","Adds a rule when something has happened that a rule would have prevented. See the <a href=\"handbook.html\">employee handbook</a>."),
 ("Closures","Reviews each closure and renews it when necessary.","Signs every containment order. No Director has ever signed one to end."),
 ("Coordination","Shares information among the four offices.","Ensures that no office knows everything the others know. Each has been told that it is the exception."),
 ("Reporting","Reports to the Secretary of the Interior on the Department’s work.","Reports to the Secretary of the Interior in general terms. No Secretary has asked a second question."),
 ],teams=[
 ("Executive staff",5,"Supports the Director and arranges meetings.","Arranges meetings and sets out the chairs."),
 ("Budget and personnel",4,"Manages spending, payroll and leave.","Manages payroll. Has been told to stop asking about the total."),
 ("Central records",3,"Maintains the Department’s official files.","Maintains the Department’s official files. Is still waiting for one."),
 ],director=("Director Amory meets with the directors of the four offices every Monday.","Director Amory meets with the directors of the four offices every Monday. Six chairs are set out, at her request.")),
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
 ("Recovery and Collections cares for 419 objects found on public land. They range from survey tools to household goods, and most are in good condition.","Recovery and Collections holds 419 objects, or 420, depending on the day. They range from survey tools to household goods. Most are in better condition than when they were found."),
 ("Each object is cataloged, numbered and stored in its own room at a steady temperature. Every room is inspected daily.","Each object has a number and a room. The floors are dusted with flour every evening and checked every morning. They are usually undisturbed."),
 ("The collection is not open to visitors. Short descriptions of selected objects are provided on this page.","The collection is kept in several places. Only two people know all of them, and they have never been introduced."),
 ],duties=[
 ("Retrieval","Collects objects reported by visitors and land managers.","Sends two people for each object. One carries it. The other watches the person carrying it."),
 ("Storage","Keeps objects in secure rooms and protects them from damp, light and heat.","Keeps each object in its own room, with a lock on the outside. Three rooms also have a lock on the inside. We did not install those."),
 ("Catalog","Describes, numbers and photographs each object.","Describes and numbers each object. Photographs are taken once. A second photograph is never the same."),
 ("Lost property","Reviews claims from people who believe an object is theirs.","Interviews anyone who claims an object. No claim has been genuine. Two people have described objects we had not found yet."),
 ],teams=[
 ("Retrieval",12,"Travels to sites and brings objects into storage.","Collected seven objects this year. Always brings one more crate than it needs."),
 ("Storage",21,"Inspects rooms and maintains equipment.","Inspects rooms. Walks between them. Does not run."),
 ("Catalog and lost property",5,"Keeps the catalog and answers claims.","Keeps the catalog. The most recent entry is not in anyone’s handwriting."),
 ],director=("Director Pruitt still inspects part of the collection in person each morning.","Director Pruitt says good morning at every door. It is not a requirement. Nobody has suggested stopping.")),
"survey-and-mapping":dict(total=26,about=[
 ("Survey and Mapping produces the maps used by visitors, land managers and other agencies. Maps are revised using field surveys and historical records.","Survey and Mapping produces two sets of maps. The public set shows where to walk. The other set is kept in a locked cabinet and redrawn every month, because the places on it do not hold still."),
 ("Field crews check trails, roads, rivers and boundaries. Changes are usually caused by weather, erosion or construction.","Field crews check trails, roads, rivers and boundaries. When a place has changed, they record it once and leave. They do not go back to make sure."),
 ("The office also keeps survey records dating to 1947. They show how public land has changed over time.","The office also keeps survey records dating to 1947. Several describe places that nobody had surveyed yet. Those are the most accurate."),
 ],duties=[
 ("Land surveys","Measures boundaries, trails and elevation on federal land.","Measures only what is known to stay the same size. The list is shorter each year."),
 ("Visitor maps","Checks maps for accuracy and reissues them as needed.","Checks maps for anything a visitor might walk toward, and removes it."),
 ("Historical records","Preserves field notes, charts and photographs.","Copies old field notes by hand. Notes that change after they are copied are left on Edith’s desk."),
 ("Scheduling","Assigns survey crews by season and region.","Posts the duty roster every Monday. E. Sorrel is to remain on it. Her shifts come back marked as worked."),
 ],teams=[
 ("Field surveys",11,"Visits sites and records measurements.","Works in pairs. The eleventh surveyor is paired with E. Sorrel, and has no complaints."),
 ("Map production",9,"Draws, checks and prints maps.","Draws the maps. Then draws the other maps."),
 ("Historical records",6,"Maintains the survey archive.","Maintains the survey archive. Sharpens the pencils."),
 ],director=("Acting Director Bexley is also responsible for training new surveyors.","From 2018 to 2023, neither of them was in the building. The office did not miss a deadline.")),
"public-information":dict(total=19,about=[
 ("Public Information answers questions from visitors, the press and elected officials. It also publishes notices and maintains the <a href=\"records.html\">Reading Room</a>.","Public Information is the reason most people have never heard of the Department. It does not lie more than it needs to. It makes true things sound tiring."),
 ("In 2026, the Department received 1,204 reports from the public. Every report received a response.","In 2026, the office answered 1,204 reports. The average caller loses interest after forty seconds. The record is nine."),
 ("The office reviews older records and releases those of general interest. Eight are now available.","The office also reads every record before it is released. Eight are now available. We remember approving six."),
 ],duties=[
 ("Visitor questions","Answers questions about closures, access and safety. See the <a href=\"about.html#questions\">frequently asked questions</a>.","Answers questions before concern becomes curiosity. New personnel practice on each other."),
 ("Press statements","Prepares statements for news organizations once information has been confirmed.","Writes statements before the incident where possible. A supply is kept for each season."),
 ("Notices","Publishes closures and changes to visiting hours.","Writes every notice twice and gives both the same number. The wrong one was sent out once. The public took it as a joke."),
 ("Records review","Checks records for personal information before release.","Removes the interesting parts. Reviewers who become interested are moved to parking permits."),
 ("Records requests","Reviews requests in the order received. See <a href=\"records-requests.html\">Records Requests</a>.","Reviews requests in the order received, including those received before the record exists."),
 ],teams=[
 ("Visitor inquiries",9,"Responds to questions and reports.","Responds to reports. Chosen for their voices, which nobody can describe afterward."),
 ("Press office",4,"Works with news organizations.","Works with reporters. Reporters rarely call twice."),
 ("Records review",6,"Prepares records for the Reading Room.","Prepares records for the Reading Room. Orders ink by the drum."),
 ],director=("Director Whitlock replies to a number of letters personally each week.","When Director Whitlock is away, somebody sits beside the second telephone. They are asked to be kind if it rings.")),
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
