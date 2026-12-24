"""The report page. The form only offers choices: never add a box to type in. The answers it gives are in script.js."""
SEEN=[
("light","Light with no identifiable source","A glow, flash or beam where there are no buildings, vehicles or people"),
("sound","Sound that appeared aware of the observer","Including sound that stopped, moved or changed when you did"),
("object","Object inconsistent with its surroundings","Anything that does not appear to belong there, whether or not it was moving"),
("animal","Animal of irregular appearance or conduct","An animal that you could not identify, or that behaved in an unexpected way"),
("time","Discrepancy in elapsed time","A visit that took much longer, or much less time, than it should have"),
("trail","Trail or road that did not match the map","Including distances, junctions and staircases that are not shown"),
("voice","Voice or telephone with no visible source","Whether or not it was speaking to you"),
("person","Person who was not present at the start of the visit","Including a member of your party whom you do not remember inviting"),
("weather","Weather limited to a small area","Rain, wind, fog or temperature that did not extend beyond a short distance"),
]
PLACES=["National park","Wildlife refuge","Desert or dry lakebed","Cave","Trail or overlook","Shoreline or lighthouse","Open field","Location not shown on any map"]
WHEN=[("morning","Morning"),("afternoon","Afternoon"),("evening","Evening"),("night","Night"),("unsure","Not certain")]
ACTION=[("left","Left the area"),("photo","Took a photograph"),("spoke","Spoke to it, or answered it"),("touched","Touched or moved it"),("returned","Left, then went back")]
WHAT=[
("Lights and sounds","Report lights, tones or voices that have no clear source, especially if they repeat at the same time or place. A note of how long it lasted is helpful.","Report anything that repeats. Once is an accident, and twice is a schedule. If it happens a third time, it is waiting for something."),
("Objects","Report objects that seem out of place, including tools, containers and old equipment. The object should be left where it is, as its position may be important.","Report the object. Do not touch it, move it or name it, and do not describe it to anyone who has not seen it. They may start to."),
("Trails and maps","Report trails, roads or distances that do not match the current map. This helps crews correct signs and prevent visitors from becoming lost.","Report any place that is not where it was, and the direction in which it went. Do not go and check."),
("Missing or additional people","Contact the nearest ranger at once if a member of your party is missing. Please also report any difference between the number of people who arrived and the number who left.","If the number is lower, we will search. If it is higher, we will still come. Do not ask which one is new."),
]
NOT=[
("Emergencies","Contact local emergency services. Do not wait for a reply from the Department.","Contact local emergency services. They are real, and they are faster than we are."),
("Ordinary wildlife","Animals behaving normally do not need to be reported, even if they are large.","Raccoons do not need to be reported. Please report them anyway, because the staff enjoy them."),
("Litter and damaged signs","Tell the staff at the site, who can usually deal with the problem the same day.","Tell the staff at the site. If the sign was damaged from behind, tell us."),
]
DESCRIBE=[
("Where you were","Describe the location using nearby features, such as a junction, bridge or signpost. Say how far you had walked from the parking area.","Describe the location. If the location has since changed its mind, describe where it was when you were in it."),
("What you noticed first","Start with the first thing that seemed unusual, and describe what you saw or heard rather than what you think it was.","The first thing noticed is usually correct. Everything after that has been adjusted, either by the witness or for them."),
("What was happening around you","Include the time, the weather and whether other people were present. If they were, say whether they noticed it as well.","Note whether the birds had stopped. It is the most useful question we have. Witnesses always remember, but only when asked."),
("What changed","Say how it ended. It may have faded, moved or stopped, or you may have left first.","Ask how it ended. If the witness says that it has not, keep them talking and send a crew."),
]
AFTER=[
("Same day","The report is read, given a case number and compared with earlier reports from the area.","The report is read aloud in a dull voice. If it is still interesting, a crew is told to start the truck."),
("Within two days","If a visit is needed, a crew of at least two people inspects the area. Most reports can be answered without a visit.","The crew has been and gone. A sign about drainage is in place, and looks as though it has been there for years. Some of them have."),
("Within ten working days","You receive an explanation, along with safety advice for the area.","The witness receives an explanation that is dull enough to repeat at dinner once, and only once. They are not contacted again unless they are right."),
("Twice a year","All reports are reviewed together to look for patterns, and the results help the Department to plan inspections and repairs.","All reports are pinned to one wall. In June, a clerk stood at the back of the room and saw that the pins made a shape. The wall has been covered."),
]
RECENT=[
("December 19, 2026","Wisconsin","Lights on a lake at night","A visitor reported a row of lights moving slowly across a lake at about 10:00 p.m. Staff confirmed that the lake is popular for ice fishing. Explained as lanterns used by people crossing the ice.","There was no ice on the lake, which the people fishing had not noticed. They were told once they had reached the shore, and have asked not to be told how far it was."),
("December 11, 2026","Arizona","Footsteps on an empty trail","A hiker heard footsteps behind them for about two miles but saw no one. The trail runs between high walls of rock, which can repeat sounds. Explained as an echo.","The footsteps reached the trailhead nine minutes before the hiker did. The clerk at the desk said good evening to them. They were wearing the same boots."),
("November 30, 2026","Oregon","Large animal near a parking area","Two visitors reported a large animal standing at the edge of the trees. The animal did not approach, and had left by morning. Explained as a bison.","There are no bison in that part of Oregon. It had been waiting there since Tuesday, and left when the right car arrived."),
("November 21, 2026","Virginia","Door in a hillside","A visitor found a wooden door set into a bank beside an old farm road. Buildings of this kind were once used to store vegetables. Explained as an old root cellar.","Locked from the inside. The witness knocked, and so did the door. The crew has asked for a list of every door that the Department is missing."),
("November 1, 2026","Montana","Missing time","A visitor returned to their car and found that it was much later than expected. Clocks had changed the night before. Explained as the end of daylight saving time.","The witness lost four hours, of which daylight saving time returned one. The other three were found on the trail by another hiker, who arrived home early."),
]
QUESTIONS=[
("Will I get into trouble for reporting something?","No. The Department welcomes reports from everyone, including reports that turn out to have a simple cause.","No. Reporting it is the safest thing you have done all day."),
("What if I am not sure what I saw?","Report it anyway. An uncertain report is still useful, provided that it describes what you noticed and says which parts you are unsure about.","Good. Witnesses who are certain worry us, because it usually means that something has explained it to them."),
("Can I go back for another look?","Please do not return until you have received a reply. The area may be unsafe, and a crew may be working there.","No. It has seen you once. Let it stay an accident."),
("What if it happens again?","Submit another report and mention the first one, as repeated reports help staff to identify the cause.","Then it is about you. Submit another report, stay with other people and keep a light on. We will be there before you finish reading the reply."),
]
def page(v,rows):
    opts=lambda L:"".join(f'<option value="{a}">{b}</option>' for a,b in L)
    party="".join(f"<option>{n}</option>" for n in ("1","2","3","4","5","6 or more"))
    R=lambda L:rows([(f"<h3>{a}</h3>",f"<p>{v(p,c)}</p>") for a,p,c in L])
    checks="".join(f'<label class="opt"><input type="checkbox" name="seen" value="{k}"><span>{t} <small>{d}</small></span></label>' for k,t,d in SEEN)
    toc=[("form","Report an observation"),("what","What to report"),("other","What to report elsewhere"),("describe","How to describe it"),("after","After you report"),("recent","Recent reports"),("questions","Common questions")]
    return f'''
<section class="pagehead">
  <div class="wrap">
    <h1>Submit a report</h1>
    <p>{v("Members of the public may use this form to report an unusual observation on public land. Every report is read, and the Department will provide an explanation.","Witness intake form. The public response is shown in the public view. The Department’s assessment is shown here.")}</p>
    <p><a href="about.html#name">Why report unusual behavior to the Department?</a></p>
    <p class="meta">This form is part of the fiction. Nothing you choose is sent or saved. In a real emergency, contact your local emergency services.</p>
  </div>
</section>
<section>
  <div class="wrap office reportpage">
    <div class="office-side">
      <div class="panel glance">
        <h2>Before you report</h2>
        <ul class="plain">
          <li>{v("Move to a safe place, using the route you came by.","Move away from the item. If it moves as well, stop.")}</li>
          <li>{v("Count the people in your party.","Count the party twice. Record both numbers.")}</li>
          <li>{v("Note the time and the nearest signpost.","Note the time, and check it against another person’s.")}</li>
          <li>{v("Do not return to take a photograph.","Do not return to take a photograph. Several witnesses are already in it.")}</li>
        </ul>
      </div>
      <nav class="panel" aria-label="On this page">
        <h2>On this page</h2>
        <ul class="sidelist">{"".join(f'<li><a href="#{a}">{b}</a></li>' for a,b in toc)}</ul>
      </nav>
    </div>
    <div class="office-main">
    <h2 id="form">Report an observation</h2>
    <p>{v("The form takes about two minutes. Please answer as well as you can, bearing in mind that it is acceptable to be unsure.","The form takes about two minutes. If it takes longer, note the time and tell a colleague.")}</p>
    <form id="report" novalidate>
      <fieldset class="pair">
        <label>Location of observation<select name="place">{"".join(f"<option>{p}</option>" for p in PLACES)}</select></label>
        <label>Time of observation<select name="when">{opts(WHEN)}</select></label>
      </fieldset>
      <fieldset>
        <legend>Nature of observation (select all that apply)</legend>
        <p class="error" id="error" role="alert" hidden>Select at least one observation to continue.</p>
        {checks}
      </fieldset>
      <fieldset>
        <label>What you did next<select name="action">{opts(ACTION)}</select></label>
      </fieldset>
      <fieldset class="pair">
        <label>People in your party at the start<select name="before">{party}</select></label>
        <label>People in your party at the end<select name="after">{party}</select></label>
      </fieldset>
      <button class="button">Submit report</button>
    </form>
    <div id="result" class="panel" tabindex="-1" hidden>
      <h2>{v("Your report has been reviewed","Case opened")}</h2>
      <p>Case <strong id="case"></strong>, <span id="where"></span></p>
      <dl class="facts">
        <div><dt>Assigned to</dt><dd id="office"></dd></div>
        <div><dt>{v("Status","Priority")}</dt><dd id="priority"></dd></div>
      </dl>
      <h3>{v("Findings","Assessment")}</h3>
      <ul class="plain" id="findings"></ul>
      <p>{v("No further action is required. The Department thanks you for visiting your public lands.","Contact the witness within one hour. Use the drainage explanation. If it does not work, ask what they do for a living, and whether they enjoy it.")}</p>
    </div>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <h2 id="what">What to report</h2>
    <p>{v("The Department is interested in anything on public land that does not have an obvious explanation. You do not need to know what it was.","Anything without an obvious explanation. Witnesses do not need to know what it was, and it is better when they do not.")}</p>
{R(WHAT)}
    <h2 id="other">What to report elsewhere</h2>
{R(NOT)}
  </div>
</section>
<section>
  <div class="wrap">
    <h2 id="describe">How to describe what you saw</h2>
    <p>{v("A good description is short, plain and in the order that things happened. These four points cover what staff need to know.","Staff are to ask these four questions, in this order, in the same voice.")}</p>
{R(DESCRIBE)}
  </div>
</section>
<section>
  <div class="wrap">
    <h2 id="after">After you report</h2>
    <ol class="steps">{"".join(f"<li><h3>{a}</h3><p>{v(p,c)}</p></li>" for a,p,c in AFTER)}</ol>
    <p>{v("The Department received 1,204 reports in 2026. The <a href='annual-report.html'>annual report</a> shows what they were about and how they were explained.","The Department received 1,204 reports in 2026 and answered 1,205. The extra answer was correct. See the <a href='annual-report.html'>annual report</a>.")}</p>
  </div>
</section>
<section>
  <div class="wrap">
    <h2 id="recent">{v("Recent reports","Recent reports and actual findings")}</h2>
{rows([(f"<h3>{d}</h3><p class='meta'>{s}</p>",f"<p><strong>{t}.</strong> {v(p,i)}</p>") for d,s,t,p,i in RECENT])}
  </div>
</section>
<section>
  <div class="wrap">
    <h2 id="questions">Common questions</h2>
{R(QUESTIONS)}
  </div>
</section>'''
