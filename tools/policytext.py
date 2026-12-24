"""Text of the Privacy, Accessibility and Records Requests pages.
Everything on Privacy and Accessibility outside the sections marked as fiction describes the real site. Keep it true."""
def rows(items): return '<ul class="rows">'+"".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a,b in items)+"</ul>"
def table(head,items,total=None):
    foot=f'<tfoot><tr><th scope="row">{total[0]}</th><td>{total[1]}</td></tr></tfoot>' if total else ""
    return f'<table><thead><tr><th scope="col">{head[0]}</th><th scope="col">{head[1]}</th></tr></thead><tbody>'+"".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a,b in items)+f"</tbody>{foot}</table>"
def steps(items): return '<ol class="steps">'+"".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a,b in items)+"</ol>"
FICTION='<p class="meta">This section is part of the fiction. It does not describe the website.</p>'
# Requests received in 2026: public label, cleared label, number. Must total 164.
REQUESTS=[("Answered: no matching record","Denied: we said there was no record",71),("Answered: record under review","Denied: we said it was under review",58),("Answered: withheld for safety or privacy","Denied: we said it was for their own good",34),("Referred to the Director","Referred to the Director",1)]
assert sum(n for *_,n in REQUESTS)==164

def policies(v): return [
dict(file="privacy",title="Privacy",
 intro=v("The Department respects the privacy of everyone who visits this site. This page explains what information the site uses, where it is kept and how to remove it.","The Department respects the privacy of everyone who visits this site. It makes other arrangements for everyone who visits its other sites."),
 real="This is a fan fiction project, not a government website. Apart from the section marked as fiction, everything on this page is true.",
 glance=("At a glance",[("Personal information collected","None"),("Cookies set by this site","None"),("Advertising and tracking","None"),("Kept on your device","One setting")]),
 parts=[
 ("collected","Information collected","<p>This site does not ask for or collect personal information. There are no accounts, mailing lists, comment sections or payments. No page asks for your name, address, email or telephone number.</p><p>The site does not use advertising, visitor counters or analytics. The people who made it cannot see who has visited, which pages were read or how long anyone stayed.</p>"),
 ("kept","What is kept, and where",table(("Information","Where it is kept"),[("Public or cleared view","On your device"),("Choices made on the report form","Not kept"),("Words typed in the search box","Your browser’s history only"),("Words typed in the Reading Room filter","Not kept"),("Requests for pages and images","GitHub, which hosts the site")])),
 ("form","The report form","<p>The <a href=\"report.html\">report form</a> is part of the fiction. It offers a set of choices and has no space to type. When you select “Submit report”, the answer is put together on your own device. Nothing is sent, and the result disappears when you leave the page.</p><p>The case number is random. It does not identify you and is not recorded anywhere.</p>"),
 ("search","Search","<p>Searches are carried out on your own device. The search page downloads a list of the text on this site, and your browser looks through it. The words you type are not sent to the site or to a search company.</p><p>Your search words do appear in the address of the results page. This means that they stay in your browser’s history, and that anyone you share the address with can see them. If JavaScript is turned off, search does not work, and the words are included in the request sent to GitHub.</p>"),
 ("device","The setting on your device","<p>Your browser remembers whether you last used the public view or the cleared view, so that the next page opens in the same one. This is the only thing the site stores. It holds a single word, either “public” or “cleared”, and it is never sent anywhere.</p><p>A few pages use today’s date, to show it, to work out a number that changes each day or to display a seasonal message. The date is read from your device and is not saved or sent.</p><p>To remove it, clear the site data in your browser’s settings. The site will then open in the public view.</p>"),
 ("hosting","Hosting","<p>The site is hosted by GitHub. Like any web host, GitHub may record technical information when a page is requested, such as your IP address. The makers of this site do not receive those records. GitHub’s own privacy statement applies to them.</p><p>Fonts, images and scripts are all stored with the site. Opening a page does not contact any other company.</p>"),
 ("links","Links to other sites","<p>The site has one outside link, to <a href=\"https://www.foia.gov/\">FOIA.gov</a>, a real U.S. government website. It appears on the <a href=\"records-requests.html\">Records Requests</a> page. That website has its own privacy policy.</p>"),
 ("changes","Changes to this page","<p>This page will be updated if the way the site works changes. The date of the last review is shown at the bottom.</p>"),
 ("sites",v("Privacy at Department areas","Privacy at Department sites"),FICTION+rows([
  ("Visitor counts",v("Staff count visitors at some overlooks and trails so that crews can find anyone who is overdue. Counts do not include names.","Staff count visitors before and after. Counts do not include names. At Harrow Basin, names are the last thing we would write down.")),
  ("Reports from the public",v("Reports are kept so that they can be compared with earlier reports from the same area. Personal details are removed before any report is published.","Reports are kept permanently. Personal details are removed before release. In three cases the person has asked for them back.")),
  ("Photographs",v("Staff may photograph trails, signs and structures during inspections. Visitors are not photographed on purpose.","Visitors are not photographed on purpose. Some appear anyway, in pictures taken before they arrived. These are kept in a separate drawer.")),
  ("Questions from visitors",v("Visitors may ask what information the Department holds about them. Staff will provide a clear answer.","If a visitor asks what the Department knows about them, the answer is “nothing”. For this website, that is correct.")),
 ])),
 ]),
dict(file="accessibility",title="Accessibility",
 intro=v("The Department aims to make this site usable by everyone. This page describes how the site works, how it has been checked and what its limits are.","The Department aims to make this site usable by everyone, including personnel who are no longer able to describe what they see."),
 real="This is a fan fiction project, not a government website. Apart from the section marked as fiction, everything on this page is true.",
 glance=("At a glance",[("Keyboard use","All pages"),("Audio or video","None"),("Smallest width checked","320 pixels"),("Last checked","December 24, 2026")]),
 parts=[
 ("keyboard","Using a keyboard","<p>Every page can be used with a keyboard alone. A “Skip to main content” link appears first when you press Tab, so that you do not need to move through the menu on every page. In the menu, the arrow beside a heading is a button that shows the pages under it. The item in use is marked with a thick orange outline.</p>"+table(("Key","What it does"),[("Tab","Moves to the next link, button or field"),("Shift and Tab","Moves back"),("Enter","Opens a link or presses a button"),("Space","Presses a button or checks a box"),("Escape","Closes an open menu")])),
 ("readers","Using a screen reader",rows([
  ("Headings and landmarks","Each page has one main heading, and the headings below it are in order. The menu, main content and footer are marked so that you can move between them."),
  ("Redacted passages","Black bars are announced as “redacted”. The hidden words are not read aloud in the public view."),
  ("The map","Each location has a text label and is also listed as a button beside the map. The details of the selected location are given as text."),
  ("Forms","Every field has a label. If the <a href=\"report.html\">report form</a> is incomplete, the error is announced. When it is complete, focus moves to the result."),
  ("Pictures","The seal on the home page has a written description. Decorative copies of it are skipped."),
 ])),
 ("sight","Text size, color and contrast","<p>Text can be enlarged using your browser’s settings. At a width of 320 pixels, no page needs to be scrolled sideways. This is similar to enlarging a page to 400 percent on a standard screen.</p><p>Text was checked against its background on every page, in both views. All of it met a contrast ratio of 4.5 to 1, or 3 to 1 for large text. The check did not include the labels on the map.</p><p>The public view has dark text on a light background. The cleared view has light text on a dark background and uses a typewriter font in some places. The stories they tell are different, so changing the view also changes the words.</p>"),
 ("motion","Sound and movement","<p>The site has no audio, video or flashing content, and nothing plays by itself. The only animation is on the button that changes the view. It is turned off if your device requests reduced motion.</p>"),
 ("checked","How the site is checked","<p>An automatic check runs before each update. It opens every page in both views at four screen widths and looks for errors, broken links and text that does not fit. Keyboard use, headings, labels and contrast were checked separately on the date shown on this page.</p>"),
 ("limits","Known limits",rows([
  ("No formal review","The site has not been tested against an accessibility standard by an outside reviewer. It has not been tested by people who use screen readers every day."),
  ("JavaScript","Search, the map details, the report form and the cleared view need JavaScript. Without it, the public text of the other pages can still be read."),
  ("Long pages","Case files and office pages are long. The headings can be used to move through them more quickly."),
  ("Language","The site is available only in English. The motto is in Latin, with a translation beside it."),
 ])),
 ("problem","Report a problem","<p>If part of the site is difficult to use, please tell the person who shared it with you. It helps to say which page you were on, what you were trying to do and what kind of device you were using.</p>"),
 ("areas",v("Access to Department areas","Access to Department sites"),FICTION+rows([
  ("Lantern Caves",v("The visitor center and first upper gallery have level paths and handrails. The lower level is closed to all visitors.","The upper gallery has level paths. The lower level has no accessible route. It has no reliable route of any kind.")),
  ("Saint Orrin Overlook",v("A paved path of 300 feet leads to the railing. Benches are provided. Visitors should allow extra time to return before dusk.","The path is paved and level for 300 feet. After dark it is still level, but it is not always 300 feet.")),
  ("Hollis Gap",v("The path is level for eleven miles and is suitable for wheelchairs. The platform can be reached by a ramp from the parking area.","The path is level, and so is the platform. The passenger will hold the door for anybody, and has asked for the ramp to be cleared of snow first.")),
  ("Lake Ansel",v("The boat landing is level and paved, with two reserved parking spaces and a bench that faces the lake.","The boat landing is level and paved. The bench faces the hut. A blanket is left on it in winter, and it is not one of ours.")),
  ("Pell Harbor",v("The harbor path is level and about half a mile long. The foundation can be reached by a short ramp.","The foundation can be reached by a short ramp. The lamp room can be reached by stairs that were removed in 1938.")),
  ("Closed areas",v("Closed areas are closed to all visitors. No exceptions are made.","Closed areas are closed to all visitors. This includes visitors who say that they are expected.")),
 ])),
 ]),
dict(file="records-requests",title="Records Requests",
 intro=v("The Department is committed to openness and makes records available whenever circumstances allow. This page explains what can be requested and how requests are reviewed.","The Department is committed to the appearance of openness. Circumstances have allowed it fifteen times, five of them without asking us."),
 real="This is a fan fiction project, and no requests are accepted here. To request real U.S. government records, visit <a href=\"https://www.foia.gov/\">FOIA.gov</a>.",
 glance=("At a glance",[(v("Requests in 2026","Requests in 2026"),"164"),(v("Answered","Denied"),v("164","163")),("Records released","15"),(v("Fee","Fee"),v("None","None. Requesters pay in other ways"))]),
 parts=[
 ("before","Before making a request","<p>"+v("Many records are already available in the <a href=\"records.html\">Reading Room</a>, including fifteen complete case files. Visitors are encouraged to look there first. The <a href=\"annual-report.html\">annual report</a>, <a href=\"notices.html\">notices</a> and <a href=\"handbook.html\">employee handbook</a> also answer many common questions.","Direct requesters to the <a href=\"records.html\">Reading Room</a> first. Most do not come back. Those who do have usually noticed something, and should be offered the <a href=\"annual-report.html\">annual report</a>. So far, no one has come back from the annual report.")+"</p>"),
 ("available","What can be requested",rows([
  ("Case files",v("Incident, survey and recovery reports that have been closed. Files that are still open are not released until the work is complete.","Closed files may be requested. No file has ever been closed, although the public copies say otherwise.")),
  ("Maps and surveys",v("Published maps, trail surveys and boundary records dating to 1947. Because older maps may be fragile, they are provided as copies.","The first map of a place may be requested. If someone asks for the second map, ask how they knew there were two.")),
  ("Inspection records",v("Routine reports on trails, structures, fences and signs, including the date of the inspection and any repairs.","These are released freely. There are nine thousand pages on fences, and all of them are true, which is what makes them useful.")),
  ("Policies and guidance",v("Rules, training summaries and instructions to staff, including past versions.","Current rules may be requested, including section 8 of the handbook. We send the blank page.")),
 ])),
 ("include","What to include","<p>"+v("Requests are made in writing. A clear request is easier to answer and usually takes less time. It should include:","Requests are made in writing. The handwriting is compared with that of current and former staff. A request should include:")+"</p><ul class=\"plain\"><li>"+v("a description of the record, in ordinary language","a description of the record. If the description is better than ours, keep it")+"</li><li>"+v("the place the record concerns, if known","the place. Pins on a map are acceptable. Pins that move are not")+"</li><li>"+v("an approximate date or range of dates","a date. Dates that have not happened yet should be circled")+"</li><li>"+v("the case number, if there is one","the case number, if there is one. The requester should not have one")+"</li></ul>"),
 ("review","How requests are reviewed",steps([
  ("Receipt",v("The request is given a number and dated. Staff check that it describes the record clearly enough for a search to begin and, if it does not, ask the requester for more detail.","The request is given a number, and the requester is given a different one. If the request arrived before the record was written, it is put aside until the record catches up.")),
  ("Search",v("The office responsible for the subject searches its files. Central records carries out a second search if the first finds nothing.","The responsible office confirms that the requester should not have known to ask. Central records then looks for the file. If the file is already on the desk, open, the request is treated as urgent.")),
  ("Review",v("Two members of Public Information read the record. The first marks details that must be withheld, and the second checks that nothing has been withheld without a reason.","The first reviewer removes anything that answers the question. The second reads what is left. If the second reviewer asks what happened next, more is removed.")),
  ("Decision",v("The request is granted, granted in part or declined, and the requester receives a written answer that gives the reason.","The request is declined, in a tone of regret. Staff are reminded that the regret should be general.")),
  ("Release",v("Released records are added to the Reading Room so that everyone can read them, not only the person who asked.","Released records are added to the Reading Room. Fifteen have been released, of which the office remembers approving ten.")),
 ])),
 ("time","How long it takes",table((v("Type of request","Type of request"),v("Usual time","Actual time")),[
  (v("Record already published","Record already published"),v("5 working days","5 working days")),
  (v("Simple request","Request about fences"),v("20 working days","Same day, with enthusiasm")),
  (v("Request involving several offices","Request that names a person"),v("60 working days","Until the person is asked")),
  (v("Record held in long-term storage","Record that does not exist yet"),v("90 working days","31 years, once")),
 ])+"<p class=\"meta tablenote\">"+v("Note: Requests are reviewed in the order received.","Note: Requests are reviewed in the order received. The order is sometimes a surprise to us. Requests about fences are answered so quickly that they are not counted.")+"</p>"),
 ("withheld","Reasons a record may be withheld","<p>"+v("The Department withholds information only when there is a reason to do so. Black bars in a record show where words have been removed. Most fall into one of these categories.","Black bars show where words have been removed. The categories below were written after the bars.")+"</p>"+rows([
  ("A. "+"Personal privacy",v("Names and details that would identify a private individual, such as a visitor or witness.","Used when the person would recognize themselves, and also when they would not, and should.")),
  ("B. "+"Visitor safety",v("Information that could lead people into a closed or dangerous area, such as the location of an unmarked entrance.","The record would make people want to visit. This is the most common reason, and the only one that is always true.")),
  ("C. "+"Record under review",v("The record is being checked or repaired and may be released later.","The record has been under review since 1951, and is making good progress.")),
  ("D. "+"Condition of the record",v("The original is damaged or too faint to copy.","The record is in perfect condition. It becomes longer each time it is read.")),
  ("E. "+"No matching record",v("A search was completed and nothing was found.","The record exists.")),
 ])),
 ("appeal","If you disagree with a decision","<p>"+v("A requester may ask for a decision to be reviewed. The review is carried out by the <a href=\"office-director.html\">Office of the Director</a>, and not by the staff who made the original decision. The result is given in writing and is final.","A requester may ask for a review. Director Amory reads every one and has never changed a decision. In 2019 she wrote “I would like to know this too” in the margin of one and sent it back to the file.")+"</p>"),
 ("year","Requests in 2026",table((v("Result","What was done"),v("Requests","Requests")),[(v(p,c),n) for p,c,n in REQUESTS],("Total","164"))+"<p>"+v("The Department received 164 requests in 2026 and responded to all of them. The most common subjects were trail closures, old maps and the history of particular sites.","The Department received 164 requests in 2026 and denied 163. The remaining request was for a file on Edith Sorrel. It was submitted in her handwriting and has been referred to the Director. It described the file correctly, including the number of pages.")+"</p>"),
 ("questions","Common questions",rows([
  ("Is there a fee?",v("No. Copies of released records are provided free of charge.","No. A fee would require a receipt, and a receipt would be a record.")),
  ("Can I ask about a relative who worked here?",v("Yes. Employment dates can usually be confirmed, although other personal details are withheld for privacy.","Yes. Dates of employment can be confirmed. If the relative is Edith Sorrel, there is no end date. Put the caller through to June Whitlock.")),
  ("Why does my copy have so many black bars?",v("Bars protect the privacy and safety of the people and places described. Reviewers are asked to remove as little as possible.","Reviewers are asked to remove as little as possible. This is as little as was possible.")),
  ("Can I ask for a record more than once?",v("Yes. Records are reviewed again each year, and a later request may have a different result.","Yes. One person has asked for the same record every May since 1975. The requests are polite, and we look forward to them.")),
 ])),
 ]),
]
