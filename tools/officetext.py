"""Longer descriptions for the office pages. Text is (public, cleared).
about: what the office is. duties: title, text. teams: name, number of people, text.
director: one more paragraph for the biography. Team sizes must add up to the staff total."""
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
 ("Field Operations is the largest office in the Department. Its crews maintain fences, signs, gates and roads in every area the Department manages, in all seasons.","Field Operations is the largest office in the Department. Most of its personnel spend their careers at a gate, facing in. They are told why on the first day. Few ask to hear it again."),
 ("When a hazard is reported, a crew inspects the site, marks a boundary and posts a notice for visitors. Many areas reopen within a few days.","When a site is reported, one crew goes in and a second crew watches from the road. If the first crew comes back and does not recognize the second, the second crew closes the road."),
 ("Crews also assist visitors who are lost or delayed. All vehicles carry maps, water and first aid supplies.","Crews also meet visitors who have been away longer than they think. Each is asked for the date, the size of the party and the color of their car. Two correct answers are enough."),
 ],duties=[
 ("Boundaries","Builds and inspects fences, gates and signs. Each boundary is walked every day.","Walks each boundary every day. Fences face inward. A boundary that has grown overnight is reported. It is not measured."),
 ("Closures","Closes areas for maintenance, weather or wildlife. The reason is posted at the entrance.","Chooses a reason from the approved list before the gate is locked. The real one is written on the back of the sign."),
 ("Visitor assistance","Finds and assists visitors who are lost or overdue.","Confirms that the correct number of visitors has been found, and that they are the correct visitors."),
 ("Night staffing","Provides overnight staff at some sites to prevent damage.","Provides overnight staff at some sites. Personnel may read on duty, but not aloud."),
 ],teams=[
 ("Site crews",84,"Staff the gates and inspect the boundaries.","Staff the gates. Rotated every ninety days, or when they begin to agree with the site."),
 ("Roads and trails",31,"Repair roads, paths, railings and drains.","Carry out real trail maintenance. Somebody has to."),
 ("Visitor assistance",25,"Answer questions on site and help visitors return safely.","Count visitors in and count them out. Any difference is discussed in the parking lot."),
 ],director=("Colleagues describe Director Dufresne as patient and difficult to surprise.","Director Dufresne has asked to be at the Harrow Basin fence on March 9, 2027. Director Amory has not replied.")),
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
