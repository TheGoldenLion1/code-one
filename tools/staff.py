"""The staff page. Everyone here is one of the 235 employees, so adding a person does not change any total.
STAFF: id, name (public, cleared), job, office slug, office name, joined, based at, then one answer to each question.
Answers are in the person's own words, so no pronouns are needed. EDITH appears in the cleared view only."""
from hiddenfile import pencil
QUESTIONS=["What I do","A typical day","Best part of the job","Advice for new colleagues"]
DIRECTORS=[
("Constance Amory","Director of the Department","director","I read every closure order myself. If you have a good idea, put it in writing and keep it short.","I have six chairs, and soon eight, and I know who each of them is for."),
("Ray Dufresne","Field Operations","field-operations","I started as a ranger, and I still carry the notebook. Good boots matter more than a good title.","I found a compass once, and it has pointed at my life ever since. I would pick it up again."),
("Harold Pruitt","Recovery and Collections","recovery-and-collections","Everything in our collection was once important to its owner, and we endeavor to treat it accordingly.","I say good night to 419 doors. Should one of them ever say it first, I shall answer. It would be rude not to."),
("Walter Bexley","Survey and Mapping","survey-and-mapping","A map is a sort of promise that you are not the first to come this way.","I am only looking after the post for a colleague. It has been thirty-five years, and I have not moved her mug."),
("June Whitlock","Public Information","public-information","The best answer is one that does not have to be given twice.","I have two telephones. I am paid to answer the first, and I would answer the second for nothing."),
("Ruth Calloway","Visitor Services","visitor-services","I have been lost, and I know how good it feels to find a person who is pleased to see you.","A lady once walked a long way to bring me home, and then she went back. I would like to be ready when it is her turn."),
("Owen Marsh","Facilities and Grounds","facilities-and-grounds","If the heating works, I have done my job. If you noticed the heating, I have not.","I’ve got a key and no door. Most people have it the other way around."),
]
STAFF=[
dict(id="payroll",name="Marian Tate",job="Payroll clerk",slug="director",office="Office of the Director",joined="1999",based=("Headquarters","Headquarters, second floor. Third on Thursdays"),a=[
 ("I see to it that all 235 of us are paid the right amount on the right day, which sounds simple and is not. I also keep the leave records and answer questions about pay stubs.","Employees: 235. Pay stubs printed: 236. I reported the discrepancy every month until 2003, when I was asked, quite kindly, what I would do if it were corrected. I had no answer to that. I do not care for having no answer."),
 ("The middle of the month is quiet. The last week is not, because timesheets arrive from every site at once, and I check each one by hand before a single payment is made.","On the last Friday, at noon, the slips go in the tray by the stairs. By four they have all been collected. I have sat and watched that tray. I have never once seen the last slip go, and in twenty-seven years I have looked away only to sneeze."),
 ("A column that adds up the first time. I am told that other people feel this way about sunsets.","In December the last slip came back with a note, saying that I had overpaid by one day. I do not overpay. I went through it line by line, with a ruler. I had overpaid by one day."),
 ("Timesheets are due on Friday morning. Friday afternoon is not Friday morning.","Do not round. She checks."),
]),
dict(id="cold-ferry",name="Elias Kwan",job="Site observer",slug="field-operations",office="Field Operations",joined="2015",based=("Cold Ferry Wildlife Refuge, Alaska","A hut at Cold Ferry, Alaska, with twelve chairs"),a=[
 ("I look after the observer’s hut, keep the daily record of weather and wildlife, and say hello to anybody who comes up by boat. You would be surprised how much I look forward to the boats.","Officially, I watch a thing that hasn’t moved since 1951, and if it moves I write down the time. I’ve got the pen right here. Full of ink! It has been full of ink for a while now."),
 ("Up before the sun to light the stove, then I walk the boundary, which takes most of the morning. Report at noon. After that I fix whatever the wind broke, and the wind is very thorough.","At noon I go out and check for a shadow, and there isn’t one, so I copy out the report, which is older than I am, and sign it. Then there’s the whole afternoon. I talk a fair bit. It’s a good listener, I’ll give it that. Last thing at night I say good night to it. We all do, and it isn’t in the instructions anywhere."),
 ("The view! On a clear morning you can see sixty miles, and I have named most of it.","The letters. Every one of us leaves one for the next, and I’ve read the lot, some of them out loud, doing the voices. I’ve started mine. So far it says that the stove sticks."),
 ("Good socks. More socks than that. And something long to read.","Bring a chair. Yes, I know there are twelve. You’ll understand by the spring."),
]),
dict(id="lantern-caves",name="Josie Ortega",job="Site crew, nights",slug="field-operations",office="Field Operations",joined="2016",based=("Lantern Caves, New Mexico","Lantern Caves, New Mexico. The left-hand chair"),a=[
 ("I’m on nights at the entrance to the lower level, making sure that the bats don’t get disturbed. I check the lights and the handrails too, so if you’ve ever held on to one, you’re welcome.","I watch a rope. Three hundred feet of really good rope, and there’s a person on the other end of it. It’s been tight since before my mom was in high school."),
 ("There are always two of us. We walk the upper galleries first, and then honestly it’s tea, crosswords and a check every hour until the sun comes up.","Every hour you write one word, tight, and you pass the pen. In 2018 I held out the pen, and there was no one in the other chair. I didn’t know what else to do, so I just kept writing. Tight. Tight. Tight. In the morning I looked at the page, and I hadn’t signed it alone. There were two sets of initials the whole way down."),
 ("How quiet it is. I’ve read more books here than I did in all of college.","So we read out loud, it’s kind of a tradition. One night I stopped halfway through a chapter because my voice was going, and I felt this tiny little tug on the line. I about died. And then I got it. She wasn’t in trouble. She wanted to know what happened next."),
 ("Bring a sweater. It’s 56 degrees in there every single day of the year, and you will forget that in July.","If it pulls, answer once, really gently, and go put the kettle on. I don’t know why that helps. It just does."),
]),
dict(id="harrow-basin",name=("Name withheld","Seven"),job="Site crew, perimeter",slug="field-operations",office="Field Operations",joined="2021",based=("Harrow Basin, Wyoming","The rim at Harrow Basin, Wyoming. No closer than 400 yards"),a=[
 ("Perimeter crew. We keep the closed area secure while maintenance is carried out. We would rather not give names, thank you.","Listening for a number. We go by numbers ourselves up here, since names aren’t safe. Mine is Seven. The other one is in the truck, in the glove compartment, written on a card."),
 ("Two fence checks a shift. We turn around anyone who took a wrong road, and we clear snow. There is a great deal of snow.","3:00 a.m. One word. We write it down. For about a minute there’s no talking. Then the coffee goes around, and we talk about dogs, or movies, or anything else you can’t count."),
 ("Stars. No other light for miles.","People want me to say it’s cruel. It isn’t. You know when a doctor has to read you a list, and is trying to do it kindly? Like that."),
 ("Dress for ten degrees colder than the forecast.","It gets to seven on March 2. I put in for that shift. I’d like to know if it pauses."),
]),
dict(id="storage",name="Bernard Oyelaran",job="Storage officer, nights",slug="recovery-and-collections",office="Recovery and Collections",joined="2008",based=("Secure storage","Secure storage. The address is known to me and not to my family"),a=[
 ("It is my privilege to inspect the storage rooms overnight, and to satisfy myself that the temperature, the humidity and the locks are all as they should be.","I walk between the rooms. One does not run. Every door has a small window, and at each one I look in and count what is there. The answer ought always to be one."),
 ("There are two rounds each night, and between them I write up the log and test the alarms. It is steady work. My daughter bought me a device that counts steps, and it tells me that I walk eight miles.","On the first round they are all facing the wall. On the second, one or two are not, and so I go in and turn them back. I always say excuse me first. It is only manners, but I have found that it makes them lighter."),
 ("A long corridor with everything in its proper place. I do not think that people appreciate a corridor.","We have a music box that has never been wound. It plays when a colleague is having a hard week. When my wife was ill, it played every night for a month, and always the same tune, very softly. I leave the corridor light on for it now. I have not been written up."),
 ("Soft shoes, if you please, and sign the log with your full name.","If something in there asks to be let out, tell it that you will pass the message on. Then you must pass it on. They know when one has not."),
]),
dict(id="surveyor",name="Priya Nair",job="Field surveyor",slug="survey-and-mapping",office="Survey and Mapping",joined="2017",based=("Headquarters and field sites","Wherever my partner has already been"),a=[
 ("I measure things: trails, boundaries, elevation, whatever the map needs next. Surveyors work in pairs, because it is safer and because otherwise you end up talking to the tripod.","Eleven field surveyors, working in pairs. Go on, do the arithmetic. Everybody does, and then they all turn and look at me. I do have a partner. She has about sixty-six years on me, professionally speaking."),
 ("Outdoors by seven. One of us measures, the other records, and we swap at lunch. In winter we check old field notes and argue about whose sevens look like ones.","I arrive, and the first stake is already in. Dead level. The notebook is open at the right page, and the pencil is warm. I measure once and read the figure out loud, and sometimes there is a small silence that I can only describe as a tick in the margin."),
 ("Standing somewhere that has never been properly mapped and thinking: well, not for long.","I slipped in October. Wet rock, entirely my own fault. The rope caught me, which was good of it, because I had not tied one on. I took a photograph of the knot. It was gorgeous."),
 ("Check your equipment the night before. Trust your partner. Label your batteries.","She walks a little ahead. That is normal. Worry if she stops."),
]),
dict(id="inspector",name="Tom Hadley",job="Trail inspector",slug="survey-and-mapping",office="Survey and Mapping",joined="2012",based=("Eastern field sites","Eastern field sites. Back since October 22, or October 20"),a=[
 ("Well, I walk. That’s most of it! I check that the signs, the distances and the maps all agree with each other, and I cover about six hundred miles a year doing it, on one very fine pair of boots.","I walk trails to see if they’re still the same length. And I’m good at it. Fourteen years, never once late back, and I’d like it noted that by my own watch I still haven’t been."),
 ("I like an early start. Photograph at every junction, notes in the afternoon, and home for dinner nine times out of ten. My wife would say eight.","So I set out at eight, walked my four hours and came back for lunch, same as ever, and there’s the whole crew in the parking lot, staring at me like I’d grown a second hat. My sandwich was still cold! They said it was Thursday. I’ve decided to take their word for it."),
 ("The folks you meet. Most of them are having the best day of their week, and they’ll tell you all about it.","I met one hiker eleven times. Now, I’ve turned this over a good deal, and what I think is, it was the same good afternoon each time. The very same one. And it was a nice one, you know? If I’d found it first, I’d have stayed in it too."),
 ("Always tell a friend when you expect to be back.","Always tell a friend when you expect to be back. And put the date."),
]),
dict(id="caller",name="Denise Fowler",job="Inquiries officer",slug="public-information",office="Public Information",joined="2012",based=("Headquarters","Headquarters. The desk nearest the second telephone"),a=[
 ("I answer questions from the public about closures, wildlife and whatever it was that they saw out of the car window. I used to be one of the people calling, so I know how it feels to be on hold.","I called up in May 2012 about a light. Turned out they were testing explanations that week, and four hundred and ninety-nine people got a boring one. I got the truth! Just like that, over the phone, while I was making pasta. I asked eleven questions, and then I asked if they were hiring."),
 ("About fifteen calls a day. Most of them are simple, some of them are hilarious, and one a week is a raccoon. If a question needs a longer answer, I sit down and write the person a proper letter.","I do drainage, in my nice voice. But every so often you get a caller who doesn’t hang up, who just goes quiet on you. Oh, I know that quiet. That was me. I put a little mark by the name, and a year later we call them back."),
 ("When a person calls up worried and hangs up laughing.","Everybody else in this office had to work it out for themselves, poor things. I’m the only one who was just told. It took nine minutes, the pasta was ruined, and I slept better that night than I had in years. I bring this up at every meeting. They’ve started bringing it up before I can."),
 ("Let them finish. People will usually tell you what they need, about one sentence after you wanted to interrupt.","There was a twelfth question, and I chickened out of it. It was whether any of you were lonely. You can ask me, if you like."),
]),
dict(id="visitor-care",name="Samuel Reyes",job="Visitor care officer",slug="visitor-services",office="Visitor Services",joined="2014",based=("Headquarters, from January 4","The waiting room. It is just past the stairs"),a=[
 ("I help visitors who have been delayed or who have lost the rest of their group. I make calls, I find coats, and I arrange the ride home.","I sit with people. That’s the job. There is a form. I fill it in afterward, and I leave most of it out."),
 ("No two are alike. It might be a lost bag in the morning, and in the afternoon a family of six who are all waiting at different gates.","I open the waiting room at eight. I wind the clock and turn the cushions. Then I sit for a few minutes, in a different chair each day. I don’t like a room to feel that it’s been left waiting."),
 ("The moment when they see the face they were looking for. I usually go and make tea at that point.","A man came back in 2019 from a walk that he started in 1987. He asked if he’d missed anything. I said that it depended what he liked. We had soup. He sends me a postcard every month. They’re mostly about soup."),
 ("Tissues, a phone charger and a clean blanket, all within reach.","Don’t say “at last”. They don’t know that it’s been long. Say “there you are”."),
]),
dict(id="supplies",name="Gwen Abbott",job="Supply driver",slug="facilities-and-grounds",office="Facilities and Grounds",joined="2005",based=("Headquarters and field sites","The truck"),a=[
 ("Furniture, tools, supplies, anything with a handle. If your site’s got a chair, a lamp or a kettle, odds are I carried it in.","I drive the list. It’s printed when I pull out. First stop for gas, there’s one more thing on the bottom, in pencil. I quit asking and started buying. Last month it was one ladder, long. Nobody’s sent for it yet."),
 ("Load up at night, get out ahead of the traffic. A long run’s three weeks and takes in most of the western states.","Radio low, passenger seat clear. Couldn’t tell you when I started doing that. Somewhere around day two the seat belt light goes off by itself, and I figure we’re good."),
 ("Everybody’s glad to see the truck. Can’t say that about every job.","They put the kettle on when they hear me on the gravel. I’ve had tea in every strange place this country’s got, and it’s the same people in all of them. First thing they ask is how the others are doing."),
 ("Check your load twice. Carry spare fuses. Carry spare spare fuses.","If it’s on there in pencil, buy the good one."),
]),
dict(id="hollis-gap",name="Calvin Brandt",job="Ranger, evenings",slug="field-operations",office="Field Operations",joined="2019",based=("Hollis Gap, Pennsylvania","Hollis Gap, Pennsylvania. The waiting room, from nine until ten"),a=[
 ("I look after the walking path at Hollis Gap and the old station beside it. The waiting room is closed for repairs, and I’m sorry about that. People ask me when it will be finished, and I’m sorry about that too.","I put on a cap, and at 9:55 I tell the passenger that the train is late. I’ve done it more than a thousand times now. You could just say the words, I suppose. But I’m sorry every time, and I think that’s the part that helps."),
 ("I start at two, walk the path both ways and clear whatever has come down in the wind. Then I check the lamps, because people do stay out later than they mean to.","Stove at nine, two cups. At 9:55 I go out and look up the line, and I really do look, because it would be wrong not to. There’s no line. There’s gravel, and usually a rabbit. Then I go back in and say it. The passenger always tells me not to worry, and asks after my mother’s knee."),
 ("The first warm evening of the year, when the whole town seems to come out for a walk at the same time.","On November 2 the window hummed, and the passenger got up. I’d wondered for years what I would say, and what I said was, “Have you got everything?” Then it stopped, and we had coffee. I was relieved. I haven’t mentioned that to the passenger. I think the passenger knows."),
 ("Carry a spare flashlight, and lend it to people. They nearly always bring it back.","Don’t ask to see the ticket. I did, in my first week, before I had read the rules. I apologized for a month. I was forgiven every single time, which was worse."),
]),
dict(id="tamsen-ridge",name="Ines Calder",job="Dispatcher",slug="field-operations",office="Field Operations",joined="2014",based=("Tamsen Ridge ranger station, Washington","Tamsen Ridge ranger station, Washington. The desk in front of the cupboard"),a=[
 ("I answer the radio at a ranger station in a rainforest. Most calls are about rain. I confirm that there is some.","At six o’clock the lookout calls in tomorrow’s weather. The lookout has no staff and no radio. The radio is in the cupboard behind me, drying my gloves. Outlook: damp, with a chance of paperwork."),
 ("Early calls from the trail crews, then the log, then the late calls from the trail crews. Evening report at six. Occasional drizzle indoors, near the filing cabinet.","At 5:59 I pick up the pen. Station, sky, wind, visibility, good night. It takes forty seconds, and in twelve years I have not crossed out a word. Then I call the crews and tell them which socks."),
 ("We had nineteen minutes of sun on August 3. I was outside for eleven of them.","One evening in April I had a terrible cold. It gave the station, the sky, the wind and the visibility, and then it said, “Soup.” There is no space on the form for that. I put it under remarks."),
 ("Waterproof the thing that you think does not need it.","Say good night back. I forgot, once. The next day was fair, exactly as forecast, but I thought that it was a little cool."),
]),
dict(id="quill-flat",name="Milo Tran",job="Assistant surveyor",slug="survey-and-mapping",office="Survey and Mapping",joined="2024",based=("Quill Flat, Texas","Quill Flat, Texas. An office of my own, currently eleven feet from where they put it"),a=[
 ("I check boundary markers, which is a real job, and I still can’t believe that they gave it to me! Each one gets measured, photographed and left exactly where it is. Especially that last part.","So I’m the one who asked about the stars. I’d love to say that I had a theory. I didn’t! It was a clear night, I was new, and I had already used up all my other questions."),
 ("Up early, because by noon the equipment is too hot to hold. Measure it, write it down, drive to the next one. I also help to redraw the local map, which needs it more often than you’d think.","First I check the marker (it’s fine, it’s always fine), and then I check everything else. They gave me an office to say thank you. It moved in November, with me in it. I had a full cup of coffee at the time, and I didn’t spill any!"),
 ("The night sky out here. I’m not even going to pretend that it’s close.","After I asked, it went completely quiet. Nobody would look at me. Then the crew chief walked all the way to the truck, came back with a shovel, handed it to me and said, “Well, go on, then.” Best day of my life."),
 ("Ask the question. If it’s a silly one, you’ve lost ten seconds.","Ask the question. If it’s a silly one, you’ve lost ten seconds. If it isn’t, somebody should go and get sandwiches."),
]),
dict(id="lake-ansel",name="Dot Lindqvist",job="Site crew, winters",slug="field-operations",office="Field Operations",joined="2010",based=("Lake Ansel, Minnesota","The shore at Lake Ansel, Minnesota. Only ever the shore"),a=[
 ("Winter crew. I put up the thin ice signs, and then I stand next to them, because people do not read signs. If a person in an orange hat has ever yelled at you to get off a lake, hello again.","I watch a hut. Every morning there are cards on the table for however many of us turned up, and I was not raised to leave a hand unplayed."),
 ("Measure the ice by the shore. Change the number on the sign. Turn back a man who says that his truck has been out on worse. Lunch. Turn back his brother.","We don’t go out there. But I’ve got good binoculars and a deck of my own, so I copy my hand onto the tailgate and play it from here. I hold up a card, and the next time I look, there’s one down on the table. I’m behind by 141 games. It doesn’t cheat. Believe me, I’ve looked into it."),
 ("The first thermos of the day. The second one is also good.","February 2022. I won one! Next morning there were two fish on the plate, same as always, and one of them had a little paper flag in it."),
 ("Ice is never completely safe. Read the sign. If you can’t find the sign, look for the hat.","Count the crew, then count the cards. If there’s one hand too few, you pack up and everybody goes home together. I had four aces the day that happened. I put them down and drove."),
]),
]
EDITH=dict(id="edith-sorrel",joined="1951",a=[
 "Surveying.",
 "I could not say how many there have been. I begin when the tea arrives.",
 "The company. Two people sit with me at all times, and most of them read very well. Please tell Josie that I would like to know how it ends.",
 "Measure once. Tie it properly. Do not wait up, but leave the light on.",
])
def page(v):
    same=lambda x:x if isinstance(x,str) else x[0] if x[0]==x[1] else v(*x)
    out=""; toc=""
    for s in STAFF:
        assert len(s["a"])==len(QUESTIONS)
        toc+=f'<li><a href="#{s["id"]}">{same(s["name"])}</a><br><span class="meta">{s["job"]}</span></li>'
        out+=f'''
      <article class="letter profile" id="{s["id"]}">
        <h2>{same(s["name"])}</h2>
        <dl class="facts">
          <div><dt>Position</dt><dd>{s["job"]}</dd></div>
          <div><dt>Office</dt><dd><a href="office-{s["slug"]}.html">{s["office"]}</a></dd></div>
          <div><dt>Joined</dt><dd>{s["joined"]}</dd></div>
          <div><dt>Based at</dt><dd>{same(s["based"])}</dd></div>
        </dl>
        {" ".join(f"<h3>{q}</h3> <p>{v(*a)}</p>" for q,a in zip(QUESTIONS,s["a"]))}
      </article>'''
    out+=f'''
      <article class="letter profile int" id="{EDITH["id"]}">
        <h2>Edith Sorrel</h2>
        <dl class="facts">
          <div><dt>Position</dt><dd>Director, Survey and Mapping</dd></div>
          <div><dt>Office</dt><dd><a href="office-survey-and-mapping.html">Survey and Mapping</a></dd></div>
          <div><dt>Joined</dt><dd>{EDITH["joined"]}</dd></div>
          <div><dt>Based at</dt><dd>Currently in the field</dd></div>
        </dl>
        {" ".join(f"<h3>{q}</h3> <p>{pencil(a)}</p>" for q,a in zip(QUESTIONS,EDITH["a"]))}
        <div class="panel memo"><h3>Note from Public Information</h3><p>We sent fourteen forms and received fifteen. We have printed what we were given. J. Whitlock.</p></div>
      </article>'''
    toc+=f'<li class="int"><a href="#{EDITH["id"]}">Edith Sorrel</a><br><span class="meta">Currently in the field</span></li>'
    return f'''
<section class="pagehead casehead">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li><a href="about.html">About the Department</a></li><li aria-current="page">Meet our staff</li></ol></nav>
    <h1>Meet our staff</h1>
    <p>{v("The people who look after public land, answer your questions and keep the lights on.","The people who stand at the gates, hold the line and keep the lights on. They were asked to be honest this time.")}</p>
  </div>
</section>
<section>
  <div class="wrap office aboutpage annual">
    <div class="panel glance">
      <h2>About this page</h2>
      <dl class="facts">
        <div><dt>Employees</dt><dd>{v("235","235, plus one")}</dd></div>
        <div><dt>Profiles</dt><dd>{v(str(len(STAFF)),str(len(STAFF)+1))}</dd></div>
        <div><dt>Photographs</dt><dd>{v("Being updated","Withheld. See below")}</dd></div>
        <div><dt>Prepared by</dt><dd><a href="office-public-information.html">Public Information</a></dd></div>
      </dl>
    </div>
    <nav class="panel toc" aria-label="On this page">
      <h2>On this page</h2>
      <ul class="sidelist"><li><a href="#directors">Directors</a></li>{toc}</ul>
    </nav>
    <div class="office-main">
      <p>{v("The Department has 235 employees across the country. Some work at headquarters, but most spend their days outdoors, at gates, on trails and in small huts a long way from the nearest town. We asked fourteen of them to tell you about their work in their own words.","Each person was sent the same four questions twice. The first set of answers was for the public. The second was for us. There was no word limit, and none was needed.")}</p>
      <p>{v("Staff photographs are being updated and will be added when they are ready.","A group photograph was taken in the parking lot in September, and it is a good one. Everyone is smiling. It has one more person in it than the parking lot did, at the back, slightly out of focus, holding a lamp. It hangs in the Director’s office.")}</p>
      <h2 id="directors">Directors</h2>
      <ul class="rows">{"".join(f'<li><div><h3><a href="office-{s}.html">{n}</a></h3><p class="meta">{t}</p></div><p>{v(p,c)}</p></li>' for n,t,s,p,c in DIRECTORS)}</ul>{out}
      <p>{v("Vacancies are filled from within the federal service. Applications are not accepted at this time.","If you have read this far and were not surprised, stay where you are. We will be in touch.")}</p>
    </div>
  </div>
</section>'''
