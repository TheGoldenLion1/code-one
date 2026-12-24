"""One-off documents in the case files: a timetable, a log page, a list of stops, a letter and a license.
Each entry says which section it follows, so that the files do not all run in the same order.
Only a few files have one. That is what makes them worth finding."""
def table(cols,rows):
    head="".join(f'<th scope="col">{c}</th>' for c in cols)
    return f'<table class="papertable"><thead><tr>{head}</tr></thead><tbody>'+"".join("<tr{0}>{1}</tr>".format(' class="int"' if r[0]=="INT" else "","".join((f'<th scope="row">{c}</th>' if k==0 else f"<td>{c}</td>") for k,c in enumerate(r[1:] if r[0]=="INT" else r))) for r in rows)+"</tbody></table>"
def facts(rows): return '<dl class="facts">'+"".join("<div{0}><dt>{1}</dt><dd>{2}</dd></div>".format(' class="int"' if r[0]=="INT" else "",*(r[1:] if r[0]=="INT" else r)) for r in rows)+"</dl>"
def docs(v,R): return {
"hollis-gap":("background",v("Posted timetable","The last timetable"),v("Copied from the notice board in the station. Fall 1957.","Copied from the notice board in the station. Fall 1957. The board has been dusted every evening since."),
 table(("Departs","Train to","Days"),[
  ("6:52 a.m.","Crosby Falls","Weekdays"),
  ("8:15 a.m.","Weller","Daily"),
  ("10:05 a.m.","Crosby Falls","Daily"),
  ("12:30 p.m.","Crosby Falls","Daily"),
  ("1:10 p.m.","Weller","Daily"),
  ("4:45 p.m.","Weller","Weekdays"),
  ("6:20 p.m.","Crosby Falls","Daily"),
  ("9:40 p.m.","Weller. Last train","Daily"),
  ("&nbsp;",v("This line is blank","&nbsp;"),"&nbsp;"),
 ])+f'<p>{v("Passengers should arrive ten minutes before departure. Trains do not wait for late passengers.","Passengers should arrive ten minutes before departure. Trains do not wait for late passengers. Passengers may wait for late trains.")}</p><p class="int">The timetable was photographed for this file in 1957. In the photograph, the blank line is slightly taller than the others. It has been photographed four times since, and is now the height of two.</p>'),
"tamsen-ridge":("timeline",v("Page from the station log","Page from the dispatcher’s log"),v("Evening radio reports, October 1961.","Evening radio reports, October 1961. The radio was in the cupboard throughout."),
 table((v("Date","Received"),v("Report","Report for the next day"),"Dispatcher’s note"),[
  ("Oct. 1","None",v("Lookout closed.","None expected.")),
  ("Oct. 3","Rain. Wind light, southwest. Visibility two miles",v("Delayed signal.","It rained.")),
  ("Oct. 4","Rain, clearing at noon. Wind west. Visibility four miles",v("Delayed signal.","It cleared at noon. I put my watch right by it.")),
  ("Oct. 12","Cool. Light rain after midnight. Wind calm",v("Two personnel at the lookout.","It began at 12:01. Our two at the lookout heard nothing, and got wet.")),
  ("Oct. 20","Fog. Wind calm. Visibility 100 yards",v("Caller thanked.","Fog. I asked who was calling. It gave the name of the station, which is the correct way to answer.")),
  ("Oct. 31","Rain. Wind southwest. Visibility three miles",v("Log signed for October.","Rain. Log signed for October. Corrections: none. I have never had a month with none.")),
 ]).replace("papertable","papertable log")),
"station-island":("readings",v("Card from the landing post","The twelve stops"),v("Transcribed in 1956. Eleven entries are withheld to protect nesting areas.","Transcribed in 1956. The names were written down exactly. By the next morning, none of the crew could read them."),
 table(("Stop","Name","Arrives"),[
  ("1",R("Not on any map"),R("Noon")),
  ("2",R("Not on any map, although it sounds familiar"),R("Noon")),
  ("3",R("Not on any map"),R("Noon")),
  ("4",R("Not on any map. By request only"),R("Noon")),
  ("5",R("Not on any map. In blue ink: lovely, but bring a coat"),R("Noon")),
  ("6",R("Not on any map"),R("Noon")),
  ("7","Station Island, Michigan","Noon"),
  ("8",R("Not on any map"),R("Noon")),
  ("9",R("Not on any map. Crossed out, then written in again"),R("Noon")),
  ("10",R("Not on any map"),R("Noon")),
  ("11",R("Not on any map. Closed on Sundays"),R("Noon")),
  ("12",R("The same as the first, spelled correctly"),R("Noon")),
 ])+'<p class="int">All twelve arrivals are at noon. The resident was asked how this could be, and said that you only have to be punctual.</p>'),
"quill-flat":("since",v("Letter to former survey staff","Letter to every surveyor who moved it"),"W. Bexley, Survey and Mapping. May 12, 2025.",
 f'''<p>Dear colleague,</p>
 <p>{v("Thank you for your work on the boundary marker at Quill Flat. Between 1977 and 2024, the marker was inspected and adjusted 31 times by eleven members of this office.","I am writing about the marker at Quill Flat, which you put back in its proper place, in the heat, and with great care. I am so sorry. It was already there.")}</p>
 <p>{v("A new survey has now confirmed the correct position. The marker has been set there, and no further adjustment is expected.","Your measurements were right. I have been through all of them, and they are lovely work. It was only the desert that was wrong, and I do not think that any of us could have been expected to measure that.")}</p>
 <p>{v("There is no need to reply to this letter. Former staff are welcome to visit the site, which is open to the public.","We have put the marker back, 341 feet from where you last left it. If you would like to come and see it, you would be very welcome. Please do not go by the old directions.")}</p>
 <p>{v("With thanks for your service,","Yours, with admiration and some embarrassment,")}<br>Walter Bexley, Acting Director</p>'''),
"lake-ansel":("background",v("Shelter license","The license on the door"),v("County copy, renewed for the winter of 2026.","County copy, renewed for the winter of 2026. It came by mail, in an envelope that was slightly damp."),
 facts([
  ("First issued","1931"),
  ("License holder",R("Left blank. A clerk has written “known” beside it")),
  ("Shelter","One, wooden, with stove"),
  ("Location",v("Lake Ansel","The middle")),
  ("Number of people",v("One or more","As many as turn up")),
  ("Purpose",v("Fishing","Company")),
  ("Remove from ice by",v("The date set by the state","“I go when it goes”")),
  ("Fee",v("Paid in full","Paid in full, in coins. The coins were warm")),
  ("INT","Extension requested","June 2018, nine days. Reason given: “They should have a light on.” Approved the same day")
 ])),
}
def after(slug,place,v,R):
    d=docs(v,R).get(slug)
    if not d or d[0]!=place: return ""
    return f'\n    <h2>{d[1]}</h2>\n    <div class="paper"><p class="meta">{d[2]}</p>{d[3]}</div>'
