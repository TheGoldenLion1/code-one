"""Correspondence with other Marvel agencies. Oldest first.
The Department only handles places and objects: it never fights, and it never takes credit.
Each memo: id, ref, date, from, to, subject (public, cleared), enclosures, paragraphs [(public, cleared)], signature,
an optional reply (from, paragraphs), and a margin note (cleared only).
A name wrapped in HIDE() is a redaction bar in the public view."""
HIDE=lambda t:("hide",t)
SH,SW,DC,SSR="S.H.I.E.L.D.","S.W.O.R.D.","Damage Control","Strategic Scientific Reserve"
MEMOS=[
dict(id="reserve",year="1948",ref="48-006",date="March 4, 1948",frm=HIDE(SSR),to="Warren Tolliver, Director",
 subject=("Offer of storage space","An offer to look after things for us"),enc=("None","One floor plan. Returned"),
 text=[("Dear Director Tolliver,","Dear Director Tolliver,"),
  ("We understand that your Department was established last year and is still looking for storage. We have space available in a secure building and would be pleased to offer it to you at no cost.","We understand that your Department has nine employees and two objects. We have three hundred employees, a laboratory and a vault. It seems to us that somebody has made an error in the arithmetic."),
  ("The building is dry, heated and staffed at all hours. Items could be delivered at any time that suits you.","We propose to take both objects off your hands and place them together in one room, where they can be compared. Our scientists are confident. They have handled worse during the war."),
  ("We would be glad to arrange a visit.","We note that you have chosen to keep them 900 miles apart. We assume that this is for lack of space.")],
 sign=("Name withheld","Office of the Director, "+SSR),
 reply=("Warren Tolliver, Director",[("Thank you for the offer. The Department has made its own arrangements and does not need additional space at this time.","Thank you for the offer. It is not for lack of space."),
  ("We hope that you find a good use for the room.","They are 900 miles apart, and each one faces the other. We have turned them both around several times. Please do not put anything of ours in a room with anything else of ours.")]),
 note="In 1952 somebody found this letter in a drawer and decided that it was worth trying once. See the record on storage arrangements, 1952. It is still under review."),
dict(id="cold-ferry",year="1951",ref="51-022",date="September 3, 1951",frm="Warren Tolliver, Director",to=HIDE(SH),
 subject=("Loan request, Alaska","Your request to borrow the Cold Ferry object"),enc=("One vehicle, returned","One truck, one cable, one knot"),
 text=[("To whom it may concern,","To whom it may concern,"),
  ("Thank you for your interest in the Cold Ferry Wildlife Refuge. The item you asked about is not available for loan. It was identified as a weather balloon and is expected to come down on its own.","You asked to borrow the object above Cold Ferry for a period of six weeks. We have no objection. It does."),
  ("The Department recovered your vehicle from the river landing on August 30. It had been left without a permit. Our crew checked the tires and the oil, and it is in good working order.","Your crew arrived on August 29 with a truck, a winch and a steel cable of its own, and did not stop at our hut to ask. Had they done so, they would have been offered coffee and told how the last two cables went."),
  ("Your vehicle has been returned. Please note that the refuge is closed to motor vehicles from May to October.","Your truck has been returned. We are sorry about the knot. It passes through both doors, around the axle and back through the steering wheel. We do not know how to undo it either. The junior member of our survey crew has asked to keep a drawing of it."),
  ("Future requests should be made in writing at least thirty days in advance.","Your driver is unhurt. He slept for eleven hours and woke in the passenger seat, with his boots cleaned.")],
 sign=("Warren Tolliver, Director","Warren Tolliver, Director"),
 note="They asked again in 1952, 1960 and 1977. The reply has not needed changes. The truck was scrapped in 1958. The knot was still in it when it went, and so it was the last thing anyone saw of it."),
dict(id="new-mexico",year="2011",ref="11-031",date="2011, exact date withheld",frm="Margaret Ostrander, Director",to=HIDE(SH),
 subject=("Use of federal land, New Mexico","The hammer in New Mexico"),enc=("Permit application, two pages","One permit application. One sign"),
 text=[("To the officer in charge,","To the officer in charge,"),
  ("The Department was not told in advance of temporary structures placed on federal land in the desert. The structures include fencing, lighting and several covered walkways. Please apply for a permit next time.","An object landed in the desert and cannot be lifted. Under our agreement of 1949, anything that lands on federal land belongs to the Department. You have built a laboratory around it. We counted forty lights. It can be seen from the highway."),
  ("The Department has experience with items of this kind and is able to advise on signs and fencing. In most cases, a single fence and one clearly worded sign are enough to keep visitors safe.","We have looked after an object that cannot be moved since 1951. In that time it has had one sign, one observer and no crowds. We recommend a fence, a dull sign and no laboratory. The sign is enclosed. It says that the area is closed for maintenance."),
  ("Local residents have asked about traffic. We suggest that you reply to them in writing.","We are told that people from the town were lining up to try to lift it, and that one of them brought a truck. This is what happens when a place looks important."),
  ("Please return the enclosed form within thirty days.","Please return the enclosed form within thirty days. Under “Owner, if known”, write what you know.")],
 sign=("Margaret Ostrander, Director","Margaret Ostrander, Director"),
 note="The owner collected it before the permit was processed. This is the only item on record ever returned to its owner. The form came back blank, apart from one word under “Owner”. It has been filed under T."),
dict(id="new-york",year="2012",ref="12-058",date="September 14, 2012",frm=DC,to="Harold Pruitt, Recovery and Collections",
 subject=("Shared cleanup, New York","One item that did not fall from the sky"),enc=("Collection receipt","Collection receipt. One photograph, taken from a distance"),
 text=[("Dear Director Pruitt,","Dear Director Pruitt,"),
  ("Debris removal in Midtown is on schedule, and most streets have reopened. During the work, our crews have been sorting items so that they can be returned to their owners.","We have now accounted for everything that came through the hole in the sky. It has been weighed, numbered and put on trucks. One item did not come through the hole. It was already under the street, and the damage only uncovered it."),
  ("One item appears to belong to the Department and may be collected during business hours. It has one of your storage labels on it.","It is a door. It is standing upright, eighteen feet below 41st Street, with no wall on either side. It has one of your storage labels on it, dated 1952. We walked around it. It is a door from both sides."),
  ("It is a door in good condition. Please bring a cart and at least two people.","It is locked. Something behind it has been knocking politely, three times, every quarter of an hour. When our foreman said “just a minute”, it waited exactly one minute."),
  ("Please sign and return the enclosed receipt.","We were told that you are the people to ask. We would like it gone by Monday. Please bring a cart.")],
 sign=("Site manager, "+DC,"Site manager, "+DC+". The crew has asked me to add “please”"),
 reply=("Harold Pruitt, Recovery and Collections",[("Thank you for letting us know. A crew will collect the item this evening. We are grateful for the care your staff have taken.","Do not open it. Do not knock back. If it asks who is there, let it wonder. I am leaving now.")]),
 note="Collected the same night. The label is genuine. The door is the one removed from our building plans. We had not wondered where it went. It is stored upright, in a room of its own, and Harold says good night to it as well."),
dict(id="leak",year="2014",ref="14-019",date="April 21, 2014",frm="June Whitlock, Public Information",to="All personnel",
 subject=("Recent news coverage","Our name in the S.H.I.E.L.D. files"),enc=("Guidance on public inquiries","Page 11,406 of the published files"),
 text=[("Dear colleagues,","Dear colleagues,"),
  ("Personnel may have seen news coverage of another agency’s records. The Department is not involved. Please refer all questions to Public Information.","S.H.I.E.L.D. has collapsed and all of its files are public. It turns out that a large part of it had been working for somebody else since 1945. I have spent the weekend reading everything that mentions us."),
  ("A small number of the published records refer to the Department by name. They concern parking, shared roads and the return of borrowed equipment.","The Department is mentioned fourteen times. Thirteen mentions are about parking. The other is an assessment of whether we should be infiltrated. It is one line long. It says that we are not worth infiltrating."),
  ("Personnel who are contacted by a reporter should be polite and should not speculate. The enclosed guidance may be helpful.","This is the best review we have ever received. Do nothing to change it. If a reporter calls, be yourselves."),
  ("No change to normal operations is needed.","I have checked whether anybody was infiltrating us regardless. One person was sent in 1983. They filed four reports about fencing, asked to stay, and retired in 2009. We gave them a clock.")],
 sign=("June Whitlock, Director, Public Information","June Whitlock, Director, Public Information"),
 note="A reporter called about the fourteenth mention. We discussed drainage for fifty minutes. The reporter thanked me. The page has been framed and hangs beside the swamp gas."),
dict(id="accords",year="2016",ref="16-027",date="June 20, 2016",frm=HIDE("Office of the Secretary of State"),to="Constance Amory, Director",
 subject=("Annual staffing survey","Whether any of us are enhanced"),enc=("Survey form, one page","Registration form for enhanced individuals, 28 pages"),
 text=[("Dear Director Amory,","Dear Director Amory,"),
  ("All federal agencies have been asked to complete the enclosed staffing survey. The information will be used to update central records.","Under the Sokovia Accords, every agency must declare any person in its service with abilities beyond those of an ordinary human being. You have not replied to our first three letters."),
  ("Please confirm the number of employees in your Department and whether any have special skills or qualifications.","Please list all such persons, with a description of what they can do, where they are kept, and who authorizes them to do it."),
  ("A reply is requested within ten working days.","We remind you that vague answers will be treated as a refusal. The Secretary has had a difficult year and is not in the mood for them.")],
 sign=("Name withheld","Office of the Secretary of State"),
 reply=("Constance Amory, Director",[("The Department has 231 employees. Several have first aid certificates, and four are licensed to operate a crane.","The Department has 231 employees. None can fly. One can tell when it is about to rain, but so can most knees."),
  ("The completed survey is enclosed. We are sorry for the delay.","One employee has not taken a day off since May 10, 1974, does not appear to have aged, and submits work from a location that we cannot reach. I have listed her ability as “surveying”. If you would like to interview her, she is 219 feet down, or more. Please do not bring a tape measure.")]),
 note="They wrote back to say that the form had been accepted and that no further action was needed. I think that nobody read it. C. Amory."),
dict(id="trucks",year="2016",ref="16-041",date="October 11, 2016",frm=DC,to="Harold Pruitt, Recovery and Collections",
 subject=("Items missing from a delivery","Somebody robbed our trucks and gave yours back"),enc=("One crate, returned","One crate. One note, handwritten"),
 text=[("Dear Director Pruitt,","Dear Director Pruitt,"),
  ("Some items have gone missing from our trucks during the past several months. We are reviewing our delivery procedures and contacting everyone whose property may be affected.","Somebody has been stealing from our trucks for years. They take alien parts and sell them as weapons. We have been asked to find out what is missing. It is a long list."),
  ("One of your crates was traveling with our shipment on September 28. We are pleased to report that it has been found.","One of your crates was on the truck that was robbed on September 28. It was gone in the morning. The next night, it was back. It had been left at our gate, the right way up, with a blanket over it."),
  ("The crate does not appear to have been opened. The seal is in place.","There was a note, which I enclose. It says: “We did not know. It would not stop looking at us. Sorry about the tape.” They had put new tape on it. It is better tape than ours."),
  ("We apologize for any inconvenience and will contact you when our review is complete.","Harold, what was in it?")],
 sign=("Deliveries manager, "+DC,"Deliveries manager, "+DC),
 reply=("Harold Pruitt, Recovery and Collections",[("Thank you for returning the crate. Nothing is missing, and no claim will be made.","A milk jug. Thank you for the blanket. It has been allowed to keep it.")]),
 note="Department crates now travel in Department trucks. The jug faces the wall. It has been quieter since it went out."),
dict(id="vanishing",year="2018",ref="18-001",date="2018, eleven days after",frm="Constance Amory, Director",to="All remaining personnel",
 subject=("Changes to opening hours","Who is still here"),enc=("Revised opening hours","Staff list. Please check your name"),
 text=[("Dear colleagues,","Dear colleagues,"),
  ("Because of reduced staffing, some areas will open later than usual. All closures remain in effect. We ask visitors for their patience.","Half of all living things are gone. I do not know why, and I do not think that anybody is coming to explain it. Closed areas are still closed, and somebody has to stand at the gates. If you are reading this, that is you."),
  ("Personnel may be asked to work at a different site for a short time. Travel costs will be paid. Anyone who needs leave should speak to their office director, and it will be granted.","If you need to go home, go home. If there is nobody at home, come here. The kettle is on at every site. There are beds at Lantern Caves, and there is always somebody awake."),
  ("Public Information will continue to answer calls. Please be patient with callers, and with each other.","I counted us myself. We had 231 employees. The halves are equal: 116 gone and 116 remaining. An odd number cannot be divided that way. I counted again, and then I stopped."),
  ("The Department extends its sympathy to everyone who has lost someone.","Nothing at any of our sites has changed. Not one of them. I had expected that to frighten me. I find that I am grateful for it.")],
 sign=("Constance Amory, Director","Constance Amory"),
 table=[("Employees before",231),("Gone",116),("Remaining",116)],
 note="One of the two people watching the line at Lantern Caves was among the gone. The log for that night still has two signatures. The line stayed tight."),
dict(id="sheriff",year="2019",ref="19-008",date="August 9, 2019",frm=HIDE("The county sheriff, New Mexico"),to="Lantern Caves visitor center",
 subject=("Letter of thanks","About the pie"),enc=("None","One pie, peach"),
 text=[("To the staff at Lantern Caves,","To whoever is on tonight,"),
  ("I am writing to thank you for your help with search and rescue training over the years. Our deputies speak highly of your crews.","You have asked me a few times why I send the pie, and I always say that it is to be neighborly. I am retiring at the end of the month, so I may as well tell you."),
  ("In 1996 your staff helped to look for a child who had been separated from her family. She was found safe the same evening.","In August of 1996 my daughter wandered off from the parking lot. She was six. We looked for nine hours. She walked out of the front entrance at 8:17 that night, not a scratch on her, eating a sandwich."),
  ("My family has always been grateful.","She said that a lady with a lamp had walked her up. She said that the lady was nice, talked about knots, and stopped at the gate because she was not finished. You people told me that it must have been a guide. I have met all of your guides."),
  ("I wish you all the best for the future.","There are fewer of us to feed this year. I made the pie the same size. Please leave a piece where she will find it.")],
 sign=("Name withheld","The sheriff, for three more weeks"),
 note="A piece was left at the gate. The plate was on the table in the morning, washed. The new sheriff has been given the recipe."),
dict(id="return",year="2023",ref="23-040",date="October 2023",frm="Harold Pruitt, Recovery and Collections",to="All returning personnel",
 subject=("Welcome back","Returning to a building that did not wait"),enc=("Parking permit, timesheet","Parking permit, timesheet, list of rooms that are no longer yours"),
 text=[("Dear colleagues,","Dear colleagues,"),
  ("Welcome back. Please collect a new parking permit and complete a timesheet for the period of your absence. Enter it as leave under rule 7.2 of the <a href=\"handbook.html\">employee handbook</a>.","Welcome back. All 116 of you have returned, each to the exact spot you left. For you it has been a moment. For us it has been five years, and we have moved some of the furniture."),
  ("Some offices have changed. A plan of each floor is available from the front desk, and colleagues will be glad to help.","Some of those spots are now storage. If you returned inside a locked room, remain calm and do not open anything. Knock on the door. If something in the room knocks first, wait for it to finish."),
  ("Your belongings have been kept for you and can be collected at any time.","We kept your desks. We were told to clear them after the second year, and nobody would do it. Your coats are where you left them. Somebody has been watering the plants. It was not me."),
  ("The Department thanks the personnel who kept its areas closed for five years.","Walter Bexley was gone for all five years. Survey and Mapping filed its reports on time throughout, in pencil. Nobody who stayed wrote them.")],
 sign=("Harold Pruitt, Director, Recovery and Collections","Harold"),
 note="W. Bexley has reviewed the five years of surveys. They are better than the usual ones. Bexley has asked for this not to be mentioned."),
dict(id="westview",year="2023",ref="23-044",date="November 2023",frm=SW,to="Constance Amory, Director",
 subject=("Traffic delays, New Jersey","A town that will not let anyone leave"),enc=("One road map","One road map. The town is not on it"),
 text=[("Dear Director Amory,","Dear Director Amory,"),
  ("A road in New Jersey was closed for a short time and has since reopened. We are writing to thank the Department for its general advice on closures.","We have a town in New Jersey that people cannot leave. It has a wall around it that nobody can see. Everyone inside seems cheerful, and nobody is themselves. The local police say that the town does not exist, and they are standing in front of the sign."),
  ("Some residents were delayed during the closure. All have now returned to their usual routine.","It appears to be broadcasting a television comedy. We have been watching it for clues. Some of the staff have become fond of it."),
  ("We would welcome any further suggestions for managing traffic in similar situations.","Has the Department dealt with a place like this before? We have a drone, a helicopter and a great many armed people, and we would like to know which to send in first.")],
 sign=("Name withheld","Response base commander, "+SW),
 reply=("Constance Amory, Director",[("The Department has no further information about Westview. Closures work best when the reason is simple and the signs are clear.","Yes. Do not send anyone in. Do not send anything in. Close the road, blame a gas line and wait for it to finish."),
  ("We are glad that the road is open again.","Whoever is in there is not attacking you. They have shut a door and would like to be left alone. We have a good deal of experience with this. The people who knock are the ones who get hurt.")]),
 note="They sent someone in."),
dict(id="island",year="2024",ref="24-016",date="2024, exact date withheld",frm=HIDE(SW),to="Walter Bexley, Survey and Mapping",
 subject=("Correction to a world map","A new piece of land shaped like a hand"),enc=("One chart","One satellite photograph. One older chart"),
 text=[("Dear Acting Director Bexley,","Dear Acting Director Bexley,"),
  ("A new area of land has been recorded in the Indian Ocean. We are asking all mapping offices to update their charts.","Something has come up out of the Indian Ocean. It is made of stone and is several hundred miles from anything. There is a head, and there is a hand. We believe that there is more of it."),
  ("The land is a natural feature and is not inhabited.","It stopped before it finished. We do not know what it is, why it stopped or whether it is likely to continue. It was not there on Tuesday."),
  ("Please confirm that your maps will be corrected in the next edition.","We are asking every mapping office in the country whether it has any earlier record of this. We do not expect one.")],
 sign=("Name withheld","Orbital survey desk, "+SW),
 reply=("Walter Bexley, Survey and Mapping",[("Thank you. The area is outside the United States and is not shown on Department maps. No correction is needed.","This is outside the United States, for which I am more grateful than I can say. It is not ours."),
  ("We are happy to share an older chart of the region for comparison.","You asked about earlier records. There is a chart of that part of the ocean in our archive, dated 1973. It shows a small pencil outline in the correct place, with a note that reads “not yet”. I enclose a copy. I would prefer not to discuss the handwriting.")]),
 note="They asked to speak to whoever drew it. They were told that she was in the field."),
]
def page(v,r):
    def who(x): return r(x[1]) if isinstance(x,tuple) else x
    same=lambda x:x[0] if x[0]==x[1] else v(*x)
    paras=lambda L:" ".join(f"<p>{same(x)}</p>" for x in L)
    out=""
    for m in MEMOS:
        t=""
        if "table" in m:
            a,b,c=[n for _,n in m["table"]]
            assert b+c==a+1,"the two halves must be one more than the staff"
            t='<table class="int"><thead><tr><th scope="col">Personnel</th><th scope="col">Count</th></tr></thead><tbody>'+"".join(f'<tr><th scope="row">{k}</th><td>{n}</td></tr>' for k,n in m["table"])+"</tbody></table>"
        reply=f'<div class="reply"><h3>Reply from {m["reply"][0]}</h3>{paras(m["reply"][1])}</div>' if "reply" in m else ""
        out+=f'''
      <article class="letter" id="{m["id"]}">
        <h2>{v(*m["subject"])}</h2>
        <dl class="facts">
          <div><dt>Letter</dt><dd>{m["ref"]}</dd></div>
          <div><dt>Date</dt><dd>{m["date"]}</dd></div>
          <div><dt>From</dt><dd>{who(m["frm"])}</dd></div>
          <div><dt>To</dt><dd>{who(m["to"])}</dd></div>
          <div><dt>Enclosed</dt><dd>{same(m["enc"])}</dd></div>
        </dl>
        {paras(m["text"])}{t}
        <p class="signed">{same(m["sign"])}</p>{reply}
        <div class="int panel memo"><h3>Note in the margin</h3><p>{m["note"]}</p></div>
      </article>'''
    toc="".join(f'<li><a href="#{m["id"]}">{m["year"]}: {v(*m["subject"])}</a></li>' for m in MEMOS)
    return f'''
<section class="pagehead casehead">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li><a href="records.html">Reading Room</a></li><li aria-current="page">Interagency letters</li></ol></nav>
    <h1>Interagency letters</h1>
    <p>{v("Selected letters and memos on routine matters shared with other agencies, including loans, permits, deliveries and road closures. Names have been withheld where the other agency asked for this.","Selected letters and memos from days when the world nearly ended. The Department was working on something else.")}</p>
  </div>
</section>
<section>
  <div class="wrap office aboutpage annual">
    <div class="panel glance">
      <h2>About these letters</h2>
      <dl class="facts">
        <div><dt>Period covered</dt><dd>1948 to 2024</dd></div>
        <div><dt>Letters</dt><dd>{len(MEMOS)}</dd></div>
        <div><dt>Held by</dt><dd><a href="office-public-information.html">Public Information</a></dd></div>
        <div><dt>Status</dt><dd>{v("Released in part","Complete. Not for release")}</dd></div>
      </dl>
    </div>
    <nav class="panel toc" aria-label="On this page">
      <h2>On this page</h2>
      <ul class="sidelist">{toc}</ul>
    </nav>
    <div class="office-main">
      <p>{v("The Department keeps a copy of every letter it sends and receives. This selection was made by Public Information in 2026 to show the range of matters on which agencies work together. Letters appear in date order. Black bars show where a name has been removed.","These are the complete versions. The public copies were made by removing whatever was interesting and adding a sentence about parking. Notes in the margin were added later by whoever was reading. Not all of them are signed.")}</p>{out}
      <p><a href="about.html#agencies">Relations with other agencies</a></p>
    </div>
  </div>
</section>'''
