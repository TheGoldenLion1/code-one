// Public / cleared view. The choice is remembered on this device only.
const root = document.documentElement;
const viewButton = document.querySelector(".view");
function setView(cleared) {
  if (cleared) root.dataset.view = "cleared"; else delete root.dataset.view;
  try { localStorage.setItem("doa-view", cleared ? "cleared" : "public"); } catch {}
}
setView(root.dataset.view === "cleared");
viewButton.addEventListener("click", () => {
  setView(root.dataset.view !== "cleared");
  filterRecords();
});

// On phones, "On this page" starts closed so that the page itself comes first. The button is hidden on wide screens.
document.querySelectorAll('nav.panel[aria-label="On this page"]').forEach((nav, i) => {
  const list = nav.querySelector("ul");
  const button = document.createElement("button");
  list.id ||= `on-this-page-${i}`;
  button.type = "button";
  button.className = "toctoggle";
  button.setAttribute("aria-controls", list.id);
  const set = open => {
    nav.classList.toggle("shut", !open);
    button.setAttribute("aria-expanded", String(open));
    button.textContent = open ? "Hide sections" : "Show sections";
  };
  button.addEventListener("click", () => set(nav.classList.contains("shut")));
  set(false);
  nav.querySelector("h2").after(button);
});

// Printing: open folded sections so that nothing is missing on paper, then close them again
let printed = [];
addEventListener("beforeprint", () => {
  printed = [...document.querySelectorAll("details:not([open])")];
  printed.forEach(d => d.open = true);
});
addEventListener("afterprint", () => printed.forEach(d => d.open = false));

// Records: search and filter. Only searches text visible in the current view.
const search = document.querySelector("#q");
const kind = document.querySelector("#kind");
function filterRecords() {
  if (!search) return;
  const hidden = root.dataset.view === "cleared" ? ".pub" : ".int, .bar";
  const term = search.value.trim().toLowerCase();
  let shown = 0;
  for (const doc of document.querySelectorAll(".doc")) {
    const copy = doc.cloneNode(true);
    copy.querySelectorAll(hidden).forEach(el => el.remove());
    const match = (!kind.value || doc.dataset.kind === kind.value) &&
      copy.textContent.toLowerCase().includes(term);
    doc.hidden = !match;
    if (match) shown++;
  }
  document.querySelector("#count").textContent = shown
    ? `Showing ${shown} ${shown === 1 ? "record" : "records"}`
    : "No matching records found. The Department can neither confirm nor deny that such records exist.";
}
search?.addEventListener("input", filterRecords);
kind?.addEventListener("change", filterRecords);
filterRecords();

// Report form: everything happens in the page; nothing is sent or stored.
const findings = {
  light: ["The light is consistent with the planet Venus, which is often visible near the horizon at this time of year.", "Possible aperture. The witness must not return to the area after dark. If the light has begun to follow a pattern, write it down and do not answer it."],
  sound: ["The sound is consistent with wind passing through rock formations. It may seem to change as you move.", "Consistent with the 1962 recording. Field Operations to respond. Ask whether any names were used, and whose."],
  object: ["The object is consistent with discarded mining equipment. Such items are common on public land.", "Recovery team dispatched. The object must not be photographed more than once, as it behaves differently when it knows."],
  animal: ["The animal is consistent with a bison. Visitors should stay at least 25 yards away.", "Not a bison. Bison do not wait for a person to finish speaking."],
  time: ["The difference in time is consistent with mild dehydration. Visitors are advised to carry water.", "Temporal displacement. Confirm the year in which the witness arrived. Do not correct them until they are sitting down."],
  trail: ["The difference is consistent with an outdated map. Current maps are available at visitor centers.", "The map was correct. Survey and Mapping to be told which part has moved, and in which direction."],
  voice: ["The voice is consistent with a nearby utility line, which can carry sound over long distances.", "Ask what the voice said, and whether the witness answered. If a woman asked what year it was, call June Whitlock at once."],
  person: ["The person is consistent with another visitor using the same trail.", "Take the names of everyone present. Compare them with the ticket log. Be polite to all of them."],
  weather: ["The conditions are consistent with local weather, which can change quickly at higher elevations.", "Rain does not usually follow one person to their car. Ask whether it is still raining on them now."]
};
const timeFindings = {
  morning: ["Low sun can make familiar objects difficult to recognize.", "Morning reports are the most reliable. The witness had not been awake long enough to expect it."],
  afternoon: ["Heat and glare can affect how distant objects appear.", "Afternoon reports are rare. Whatever it was, it did not mind being seen."],
  evening: ["Changing light at dusk is a common cause of reports.", "Ask for the exact minute. If the answer is 8:17 p.m., the case goes to the Director."],
  night: ["It is difficult to judge size and distance after dark.", "Ask what the witness was doing there at night. Most will not remember deciding to go."],
  unsure: ["Visitors often lose track of time outdoors.", "The witness does not know what time it was. Find out whether their watch does."]
};
const actionFindings = {
  left: ["You took the correct action by leaving the area.", "The witness left. Confirm that they left alone."],
  photo: ["Photographs taken in poor conditions may not show the subject clearly.", "Ask to see the photograph. Count the people in it. Do not say the number aloud."],
  spoke: ["Speaking aloud can produce an echo in some locations.", "The witness spoke first, which will be remembered. Move the case to the top of the list."],
  touched: ["Objects on public land should be left where they are found.", "The witness has held it. Note which way it is pointing now."],
  returned: ["Returning to the area is not recommended.", "The witness went back. Compare the two descriptions, and if the second is calmer, send a crew."]
};
// Which office takes the case. The first match in this order wins.
const officeFor = [["voice", "Public Information"], ["trail", "Survey and Mapping"], ["object", "Recovery and Collections"],
  ["time", "Visitor Services"], ["person", "Visitor Services"]];
function partyFinding(before, after) {
  if (before === after) return ["The size of the party was recorded correctly.", "The numbers match. Confirm that they are the same people."];
  return parseInt(after) > parseInt(before)
    ? ["The size of the party was recorded incorrectly.", "More people returned than left. Do not ask which one is new. Schedule an annual check-in."]
    : ["Members of the party may have returned to their vehicles early.", "Fewer people returned than left. Begin a search. Do not take a tape measure."];
}
const form = document.querySelector("#report");
form?.addEventListener("submit", event => {
  event.preventDefault();
  const data = new FormData(form);
  const seen = data.getAll("seen");
  const error = document.querySelector("#error");
  error.hidden = seen.length > 0;
  if (!seen.length) { form.querySelector("[name=seen]").focus(); return; }
  document.querySelector("#case").textContent =
    `DOA-${new Date().getFullYear()}-${Math.floor(10000 + Math.random() * 90000)}`;
  document.querySelector("#where").textContent = data.get("place");
  const list = document.querySelector("#findings");
  const pairs = [...seen.map(key => findings[key]), timeFindings[data.get("when")],
    actionFindings[data.get("action")], partyFinding(data.get("before"), data.get("after"))];
  const urgent = data.get("before") !== data.get("after") || seen.length > 2 ||
    ["spoke", "touched", "returned"].includes(data.get("action"));
  document.querySelector("#office").textContent =
    officeFor.find(([key]) => seen.includes(key))?.[1] ?? "Field Operations";
  document.querySelector("#priority").innerHTML = urgent
    ? '<span class="pub">Complete</span><span class="int"> High. Personnel have already left.</span>'
    : '<span class="pub">Complete</span><span class="int"> Routine. Personnel are nearby.</span>';
  list.replaceChildren(...pairs.map(pair => {
    const li = document.createElement("li");
    ["pub", "int"].forEach((name, i) => {
      const span = document.createElement("span");
      span.className = name;
      span.textContent = pair[i];
      li.append(span);
    });
    return li;
  }));
  const result = document.querySelector("#result");
  result.hidden = false;
  result.focus();
});

// Open a record when it is linked to directly.
function openLinked() {
  const target = document.getElementById(location.hash.slice(1));
  if (target?.matches(".doc")) { target.open = true; target.scrollIntoView(); }
}
addEventListener("hashchange", openLinked);
openLinked();
// A link to the record already in the address bar does not change the address, so open it here.
document.addEventListener("click", event => {
  if (event.target.closest?.('a[href^="#"]')?.hash === location.hash) openLinked();
});

// Harrow Basin countdown (cleared view). The voice says one number a day at 3:00 a.m.: 85 on December 14, 2026,
// and zero on March 9, 2027. The date comes from the visitor's device and is not stored or sent.
function lastNumber(now = new Date()) {
  const day = new Date(now.getTime() - 3 * 3600000);
  const left = Math.round((Date.UTC(2027, 2, 9) - Date.UTC(day.getFullYear(), day.getMonth(), day.getDate())) / 86400000);
  return Math.min(85, Math.max(0, left));
}
document.querySelectorAll("[data-count]").forEach(el => { el.textContent = lastNumber(); });

// Holiday greeting on the home page: December 20, 2026, through January 1, 2027, on the visitor's device.
const greeting = document.querySelector("#greeting");
if (greeting) greeting.hidden = !(Date.now() >= new Date(2026, 11, 20) && Date.now() < new Date(2027, 0, 2));

// Map page. Each pair is [public text, cleared text].
const mapSites = {
  harrow: {
    title: "Harrow Basin", state: "Wyoming", file: "case-harrow-basin.html",
    status: ["Closed through March 31, 2027", `Active containment. Last number heard: ${lastNumber()}.`],
    desc: ["The basin is closed for scheduled trail maintenance while crews replace fencing and signs around the full boundary. Visitors on nearby roads may notice low-level equipment noise, especially at night.",
      "No equipment is present. The hum used to rise in pitch when personnel approached. Since December 14 it has been a voice, counting down by one each day, and it will reach zero on March 9, 2027."],
    facts: [["Access", "No entry", "No entry. 400-yard perimeter"], ["Hours", "Closed", "3:00 a.m., once a day"], ["Facilities", "None during the closure", "One truck. All names are left in it"],
      ["Last inspected", "December 18, 2026", "Continuous since March 9"], ["First closed", "1962", "1962. Hum resumed 2026"]]
  },
  lantern: {
    title: "Lantern Caves", state: "New Mexico", file: "case-lantern-caves.html",
    status: ["Lower level closed", "Active containment. One person unaccounted for."],
    desc: ["The lower level is closed to protect roosting bats. The upper galleries open each summer for guided tours of about forty minutes, on which tape measures and measuring apps are not permitted.",
      "The lower level is eleven feet deeper than recorded in the 1974 survey, and it deepens when it is measured. One line goes down. Two people watch it at all times, and it has never gone slack."],
    facts: [["Access", "Upper galleries only", "Upper galleries only. Two people at the line"], ["Hours", "Tours from June to September", "All hours, in pairs"], ["Facilities", "Visitor center, level path, handrails", "One kettle. Keep it filled"],
      ["Last inspected", "June 5, 2026", "Continuous since 1974"], ["First closed", "1974", "1974. Depth now 230 feet"]]
  },
  "cold-ferry": {
    title: "Cold Ferry Wildlife Refuge", state: "Alaska", file: "case-cold-ferry.html",
    status: ["Closed to aircraft", "Active containment. Object still in place."],
    desc: ["Low-flying aircraft are prohibited all year to protect nesting birds. The refuge is open to visitors on foot and by boat, who are asked to stay at least 100 yards from nesting areas.",
      "A dark metal sphere has remained stationary at 900 feet since 1951. It casts no shadow, and birds avoid the area. Two cables were used to pull it down, and both were returned tied in a knot."],
    facts: [["Access", "On foot. No aircraft below 2,000 feet", "One observer. No aircraft, no cables"], ["Hours", "Open all day", "One observer, always"], ["Facilities", "River landing. No services", "One hut, one stove, too many chairs"],
      ["Last inspected", "August 14, 2026", "Daily. No change since 1951"], ["First closed", "1951", "1951"]]
  },
  "saint-orrin": {
    title: "Saint Orrin Overlook", state: "Utah", file: "case-saint-orrin.html",
    status: ["Open, daylight only", "Restricted. Annual check-ins continue."],
    desc: ["A viewing area on the rim of a dry valley, reached by a paved path of 300 feet. Because the ground beyond the path is uneven and unlit after sunset, visitors must return to their vehicles by dusk.",
      "After sunset, the overlook faces a different valley, with a river. In 2003, fourteen people walked out and fifteen returned. Personnel must count their party before departure."],
    facts: [["Access", "Daylight hours", "Daylight hours. Count before and after"], ["Hours", "Sunrise to dusk. Closes 4:30 p.m. in winter", "Sunrise until the river appears"], ["Facilities", "Parking, ticket desk, benches", "Parking. Face it"],
      ["Last inspected", "November 20, 2026", "Nightly, facing the parking lot"], ["First limited", "2003", "2003"]]
  },
  lakebed: {
    title: "Dry lakebed", state: "Nevada", file: "case-lakebed-compass.html", clearedOnly: true,
    status: ["", "Recovery site. Item 88-014 contained."],
    desc: ["",
      "A compass signed out by Edith Sorrel in 1974 was recovered here in 1988. It points to the last person to hold it. There were no footprints near it, and the sand beneath it was damp."],
    facts: [["Access", "", "There is no reason to go back"], ["Hours", "", "None"], ["Facilities", "", "None. It is left off the public map on purpose"],
      ["Last inspected", "", "July 1988"], ["First recorded", "", "1988"]]
  },
  "pell-harbor": {
    title: "Pell Harbor", state: "Maine", file: "case-pell-harbor.html",
    status: ["Open", "Under observation. Light still in use."],
    desc: ["The grounds of a former lighthouse station. Visitors may walk on the foundation and along the harbor wall, where some of the keepers’ initials can still be seen.",
      "The tower was taken down in 1938. The light is seen every night, 90 feet above an empty foundation. Every ship that has followed it has arrived safely."],
    facts: [["Access", "All year", "All year. Do not climb"], ["Hours", "Sunrise to sunset", "The light keeps its own"], ["Facilities", "Parking, harbor path, handrail", "As above, and a staircase that is not there"],
      ["Last inspected", "October 2, 2026", "October 2. Footprints fresh"], ["First recorded", "1967", "1938"]]
  },
  "station-island": {
    title: "Station Island", state: "Michigan", file: "case-station-island.html",
    status: ["Open", "Under observation. Present most afternoons."],
    desc: ["A small island in Lake Superior with one trail and a picnic area. The trail, which is about one mile long, returns to the landing. Boats may land after noon, when the morning fog has cleared.",
      "The island is not there between dawn and noon. It has one resident, who has not mentioned it. Visitors are usually offered tea."],
    facts: [["Access", "By boat, after noon", "After noon. Leave before dawn"], ["Hours", "Noon to sunset", "Noon to dawn"], ["Facilities", "Landing and picnic tables. No drinking water", "Tea"],
      ["Last inspected", "September 14, 2026", "September 14, 12:05 p.m."], ["First recorded", "1956", "1956. Earlier charts disagree"]]
  },
  "bitter-fork": {
    title: "Bitter Fork Trail", state: "West Virginia", file: "case-bitter-fork.html",
    status: ["Open", "Under observation. Do not measure."],
    desc: ["A forest trail of moderate difficulty with several stream crossings. Most visitors complete it in about four hours, although extra time should be allowed for the return walk.",
      "The trail is four miles long on the way in and six on the way out. Those who have walked it twice in one day will not discuss it. The staircase is not ours."],
    facts: [["Access", "All year", "All year. One direction preferred"], ["Hours", "Sunrise to sunset", "Sunrise to sunset, not always of the same day"], ["Facilities", "Parking and trail signs", "Parking. Leave a note in the car with the date"],
      ["Last inspected", "October 20, 2026", "October 20. Inspector back October 22"], ["First recorded", "1953", "1953"]]
  },
  "marrow-swamp": {
    title: "Marrow Swamp", state: "Georgia", file: "case-marrow-swamp.html",
    status: ["Open", "Under observation. One set of footprints."],
    desc: ["Wetland with a raised boardwalk and good views of wading birds. Visitors must remain on the boardwalk at all times and should take care in winter, when boards may be slippery.",
      "A line of bare footprints begins in the middle of the swamp and leads out. A new set appears each month and stops at the parking area. This month they stopped beside a car."],
    facts: [["Access", "Boardwalk only", "Boardwalk only. Look down first"], ["Hours", "Sunrise to sunset", "Sunrise to sunset"], ["Facilities", "Boardwalk, handrails, parking", "Boardwalk, handrails. One parking space is taken"],
      ["Last inspected", "December 1, 2026", "December 1. Smaller this month"], ["First recorded", "1984", "1984"]]
  },
  "section-40": {
    title: "Section 40", state: "Kansas", file: "case-section-40.html",
    status: ["Open", "Under observation. Do not answer."],
    desc: ["One square mile of open grassland used for grazing. Visitors may cross on foot during daylight. Please close every gate, even if it was open when you arrived.",
      "A telephone rings in an empty field whenever the second telephone in Public Information does. The dial tone can now be heard at the surface."],
    facts: [["Access", "On foot", "On foot. Outside the inner fence"], ["Hours", "Daylight", "It has rung at all hours"], ["Facilities", "None", "No telephone. This has been checked"],
      ["Last inspected", "November 6, 2026", "November 6. Dial tone present"], ["First recorded", "1979", "1979"]]
  },
  "hollis-gap": {
    title: "Hollis Gap", state: "Pennsylvania", file: "case-hollis-gap.html",
    status: ["Open", "Under observation. No train due."],
    desc: ["A level walking path along eleven miles of former railroad, with a preserved station from 1889. The waiting room is closed for repairs, but visitors may walk along the platform.",
      "The station closed in 1957. One passenger is still in the waiting room, with a valid ticket for the 9:55. There is no 9:55, and there is no track."],
    facts: [["Access", "All year, from either end of the path", "All year. Knock first"], ["Hours", "Sunrise to sunset", "9:00 to 10:15 p.m., in the cap"], ["Facilities", "Parking, benches, restrooms", "Stove, bench, coffee"],
      ["Last inspected", "October 6, 2026", "Last night. Delayed"], ["First recorded", "1957", "1957"]]
  },
  "tamsen-ridge": {
    title: "Tamsen Ridge", state: "Washington", file: "case-tamsen-ridge.html",
    status: ["Open", "Under observation. Report at 6:00 p.m."],
    desc: ["A former fire lookout above a temperate rainforest, reached by a steady climb of three miles. Visitors may walk around the base of the tower, but the cabin is locked to protect its original furniture.",
      "The lookout has been empty since 1961. Every evening it radios in a weather report for the next day, and it has not been wrong. The radio is in a cupboard at the ranger station."],
    facts: [["Access", "All year", "All year. Leave the chair free"], ["Hours", "Sunrise to sunset", "6:00 p.m., for about a minute"], ["Facilities", "Parking, picnic table, trail signs", "Desk and chair. No radio"],
      ["Last inspected", "June 11, 2026", "June 11. No dust on the chair"], ["First recorded", "1961", "1961"]]
  },
  "quill-flat": {
    title: "Quill Flat", state: "Texas", file: "case-quill-flat.html",
    status: ["Open", "Under observation. Do not move the marker."],
    desc: ["Six square miles of level desert with wide views and a historic boundary marker from 1936. There is no shade, and visitors should carry plenty of water.",
      "Surveyors put the boundary marker back in the right place 31 times. In 2025 they found that it had never moved. The desert is going northeast, eleven feet at a time."],
    facts: [["Access", "On foot from the parking area", "On foot. Distances vary"], ["Hours", "Open all day", "Open all day. It moves at night"], ["Facilities", "Parking and one picnic table", "Parking, for now. The table stays put"],
      ["Last inspected", "November 9, 2026", "November 9. Marker correct"], ["First recorded", "1977", "1977"]]
  },
  "lake-ansel": {
    title: "Lake Ansel", state: "Minnesota", file: "case-lake-ansel.html",
    status: ["Open. Stay off the ice", "Under observation. Hut present, stove lit."],
    desc: ["A lake of 900 acres that is popular for boating and fishing in summer. In winter the shore remains open, but visitors must stay off the ice while warning signs are in place.",
      "An ice fishing hut appears on the first morning that the lake freezes, with the stove already lit. The ice has never been thick enough to hold it. Do not go out, even if you are asked."],
    facts: [["Access", "Shore and boat landing", "Shore only"], ["Hours", "Open all day", "The lamp is on all night"], ["Facilities", "Boat landing, parking, rescue sled", "As above. Coffee is made, but not for us"],
      ["Last inspected", "December 5, 2026", "Every morning. Ice one inch"], ["First recorded", "1993", "1993. License issued 1931"]]
  }
};
// Visitor details for each map location, shown under the map. Each entry is [public text, cleared text].
const visitLabels = ["Getting there", "Parking", "What to expect", "Best time to visit", "What to bring"];
const mapVisits = {
  harrow: [
    ["All access roads are closed at the outer gate, about four miles from the basin, and there is no through route. Drivers should follow the signs for the detour, which adds about twenty minutes.", "Personnel stop at the outer gate and empty their pockets of anything with a name on it. The last four miles are driven with the radio off. It has started to join in."],
    ["There is no parking at the closed area. Drivers are asked not to stop beside the fence, because crews need the road for equipment.", "One truck, facing out, with the keys in it. It is checked every shift and has not been needed."],
    ["The basin cannot be seen from the road. Drivers may notice temporary fencing, warning lights and a low hum from equipment.", "A wide, empty basin and a number, which is spoken once, at 3:00 a.m., in a pleasant voice. New crew members usually ask to hear it again. It does not repeat itself."],
    ["The area is closed. Rangers can suggest similar trails nearby, most of which are at their best from June to September.", "Before March 9."],
    ["Visitors should not travel to this area during the closure. A reopening date will be published in Notices when it has been set.", "A coat, a flask and a shift number. Leave letters, rings and engraved watches at home."]
  ],
  lantern: [
    ["The caves are at the end of a paved road, about thirty miles from the nearest town. The last ten miles are winding, and there is no fuel along the way.", "The road is thirty miles long and is measured only by the county. It has stayed the same length, for which we are grateful."],
    ["Parking is free and is a short walk from the visitor center, with spaces for buses at the far end. In summer the lot is often full by 11:00 a.m.", "Night crews park beside the entrance, under the light. A box of handrails has been in the third space since 1974. Please go around it."],
    ["Guided tours of the upper galleries last about forty minutes. The path is level and lit, and groups are limited to twelve. The lower level cannot be seen from the tour route.", "One shaft, one gate and one line, which is tight. Two chairs, a lamp and a shelf of books. Several of the books have a bookmark that does not belong to either chair."],
    ["June to September, when tours are running. The first tour of the day is usually the quietest. The temperature underground is the same all year.", "May 10, if you would like to leave a cup of tea. Do not wait to see who drinks it."],
    ["A jacket, as it is 56 degrees in the caves all year, and shoes with a good grip. Tape measures and phones with measuring apps should be left in your vehicle.", "A sweater and something to read. If you are asked how the book ends, answer honestly."]
  ],
  "cold-ferry": [
    ["There are no roads to the refuge, which can be reached only by boat or on foot. Boats use the river landing, which is open from May to October, depending on ice.", "By boat, twice a year. The boat that brings the new observer takes the old one home. They pass each other on the landing, and it takes longer than you would think."],
    ["There is no parking. Boats may be tied up at the landing for up to three days.", "There is no parking. A S.H.I.E.L.D. truck was left at the landing in 1951. It was returned, along with a knot that they were not able to undo."],
    ["Wetland, low hills and long views. There are no marked trails or services, and the nearest hut is for staff only.", "Wetland, low hills and a metal sphere. Most visitors never look up. Those who do tend to say that they had not noticed it before, and then stop mentioning it."],
    ["June to August, when the days are long and the ground is firm. Insects can be troublesome in July.", "Noon on a clear day, when everything else has a shadow."],
    ["Waterproof boots, warm clothing, food for an extra day and sealed containers. Bears are active from May to October.", "Good socks, something long to read and a chair. There are twelve chairs already, which is not a reason to come without one."]
  ],
  "saint-orrin": [
    ["The overlook is at the end of a paved road in southern Utah, about twenty miles from the nearest town. It is marked by brown signs and may be icy in winter.", "Follow the brown signs. After dark there is another sign, which is blue and gives a distance in leagues. Do not follow that one."],
    ["Free parking for thirty vehicles, with two accessible spaces beside the path. The parking area closes at the same time as the overlook.", "Thirty spaces. Park facing the exit. After sunset, personnel stand here, face the vehicles and count."],
    ["A level, paved path of 300 feet leads to a railing with a view across a dry valley. Benches are provided, and most visits last about half an hour.", "A dry valley until sunset. After that there is a river, a bell and a light on the far side. It used to wait for us to wave."],
    ["Mornings in spring and fall, when it is cool and the light is clear. Summer afternoons are hot, and there is no shade.", "Mornings. All of the trouble has been in the evening."],
    ["Water, a hat and sun protection. Tickets should be kept until you leave, as staff may ask to see them.", "A list of everyone in your party, written before you arrive and checked when you leave. Look at your ticket as well. It should be on this year’s paper."]
  ],
  lakebed: [
    ["", "It is off the map, and there is no sign. A ranger who has been there before can find it. That ranger is now a director and does not offer."],
    ["", "The lakebed is flat for eleven miles, so park anywhere. There will be no other tracks. When you turn around, there will not be yours either."],
    ["", "Nothing, apart from one damp spot about the size of a dinner plate. It has been damp since 1988, and it has not rained there since."],
    ["", "Not at 8:17 in the evening."],
    ["", "A compass, so that you can see it behave normally."]
  ],
  "pell-harbor": [
    ["The station grounds are at the end of the harbor road, about a mile from the center of town. The road is narrow, and larger vehicles should park in town and walk.", "By road in daylight. By water at night, follow the light. It has never brought anyone to the wrong place, although two crews have said that they were aiming for somewhere else."],
    ["Free parking for twelve vehicles beside the harbor wall. Please leave the turning area clear.", "Twelve spaces. The one nearest the foundation is left empty in the evenings. This is not a rule. The town simply does it."],
    ["A level path of about half a mile along the wall, and the round stone foundation of the former tower. Keepers’ initials can be seen in several of the stones.", "A round foundation, wet footprints and, from the water, three people in a lamp room that is not there. There used to be one."],
    ["May to October. Clear evenings before sunset are popular with photographers. Winter storms can send waves over the wall.", "A bad night at sea. It has never been brighter than it was in the storm of 1978."],
    ["A windproof jacket and shoes with a good grip. Stone can be slippery after rain, and there are no shops or restrooms at the grounds.", "A flashlight, which you will not need. If you bring a cake, address it to the keeper and collect the plate in the morning."]
  ],
  "station-island": [
    ["By private boat only. The crossing takes about forty minutes in calm weather. Boats should not arrive before noon, when the fog clears.", "By boat, after noon. If you are early, wait at least 300 yards away. It will not be there, and then it will, and the water will not move."],
    ["Leave vehicles at the marina on the mainland. The island’s dock has room for four small boats, and visitors may tie up until sunset.", "Room for four boats, and a fifth space that is kept clear. The timetable says that it is for connections."],
    ["A trail of about one mile that passes through birch and pine and returns to the landing. There are picnic tables beside the garden. The only house on the island is private.", "One mile, one house, one resident. You will be asked whether you had a good crossing, and given the right cup."],
    ["June to early September. Fog is more common in the fall and can last until early afternoon.", "Early afternoon, so that you can finish your tea. It was late once this year. The resident does not expect it to happen again soon."],
    ["Drinking water, warm layers and a current lake chart. Check the weather before you cross, and take all litter home.", "Something for the table. Jam is appreciated. If you mean to stay past dawn, bring a coat, because it depends on the stop."]
  ],
  "bitter-fork": [
    ["The trailhead is signposted from the county road, about nine miles from the nearest town. The last two miles are gravel and are suitable for most vehicles.", "Nine miles from town, and nine miles back. The road behaves. It is only the trail that does not."],
    ["Free parking for fifteen vehicles at the trailhead. Vehicles may not be left overnight.", "Fifteen spaces. If a car has been here for less than three days, do not report it. Leave the engine cold and the note where it is."],
    ["Four miles to the end of the trail and four miles back, through hardwood forest beside a stream. The walk takes about four hours. The surface is uneven, with several crossings.", "Four miles in and six miles out. One staircase, which is not ours. One hiker, who is very polite. All of it takes four hours, according to your own watch."],
    ["April to June for wildflowers and mid-October for fall color. Start before noon, because it becomes dark early under the trees.", "Any afternoon. It is reported to be the same one."],
    ["Water, food, a light and sturdy waterproof boots. Phone reception is poor, so carry a paper map.", "Lunch, and eat it before you start. One watch is enough. Do not bring a measuring wheel."]
  ],
  "marrow-swamp": [
    ["The entrance is on the county road, about twelve miles from the nearest town. The gate opens at sunrise and is locked at sunset.", "The gate is locked at sunset. It has never been found open in the morning. Whoever comes out of the swamp waits for us to unlock it, or does not need us to."],
    ["Free parking for twenty vehicles. The spaces nearest the boardwalk are reserved for visitors who need them.", "Nineteen spaces. The other has been taken since November. The car has been locked the whole time, and the driver’s seat is damp."],
    ["A raised boardwalk of half a mile, with handrails and a viewing platform at the end, from which herons and egrets are often seen. Some sections are being replaced this winter.", "A boardwalk with a bench at the end that faces the middle of the swamp. The bench is comfortable. You may find that you have moved over to make room."],
    ["The first hour after sunrise, when birds are most active. Spring and fall are cooler and have fewer insects.", "Any day but the first of the month. On the first, give them an hour."],
    ["Shoes with a good grip, insect repellent and binoculars. There is no drinking water on site.", "A clean towel, if it is the last day of the month. Hang it on the hook, and do not feel that you need to stay."]
  ],
  "section-40": [
    ["The land is on a gravel county road, about fifteen miles from the nearest town. There is no sign, and visitors should enter through the gate on the south side.", "There is no sign, because every sign that said what it was made people stop. Use the south gate, and close it behind you, even if you did not open it."],
    ["There is no parking area. Vehicles may be left on the wide shoulder of the county road, clear of the gate.", "Park on the shoulder and switch off your phone. If it rings anyway, it is not for you."],
    ["Open, level grassland with no marked trails. A small area in the center is fenced to protect new grass. Cattle are often present from April to November.", "Grass, sky and a fence around nothing. Inside, there is a circle of greener grass about as wide as a well. It was not there last year."],
    ["May and June, when the grassland is in flower. There is no shade, and storms can arrive quickly in summer.", "It is a good place to be on a quiet evening. The cattle seem to think so. They stand in a ring, facing inward, and listen."],
    ["Water, sun protection and long trousers. Dogs must be kept on a leash when cattle are present.", "Today’s date, written down. You may be asked for it, and it is easy to forget when you are surprised."]
  ],
  "hollis-gap": [
    ["The station is at the end of a paved road, three miles from the state highway. The other end of the path is in the next town and is signed from the main street.", "Take the road to the station. There is a sign for the railroad on the highway. It has been taken down twice, and the passenger was sorry to hear it."],
    ["Free parking for thirty vehicles beside the station, and ten more at the far end of the path.", "Thirty spaces. Leave the one nearest the platform free, in case a person is being met."],
    ["A wide, level path through forest, two iron bridges and a small station with its original ticket window. A display on railroad history can be seen through the window.", "The display will look up and nod. Nod back. If a visitor asks how it is done, say that it is a volunteer."],
    ["Early to mid-October for fall color. Weekday mornings are the quietest.", "Any evening, before 9:55. On November 2, bring a second ranger and stay off the path."],
    ["Comfortable shoes, water and a light jacket, as the valley can be cool. Bicycles are welcome.", "Coffee and something to read. The passenger will ask about your family, and will remember what you said."]
  ],
  "tamsen-ridge": [
    ["The trailhead is at the end of a paved forest road, about twenty miles from the nearest town. The trail climbs 1,900 feet in three miles and is well marked.", "Follow the forest road to the end. If the crew at the gate is putting on waterproofs under a clear sky, do the same."],
    ["Free parking for fifteen vehicles at the trailhead. The road may be closed by fallen trees after storms.", "Fifteen spaces. The road is cleared before the trees come down, which saves time."],
    ["Mossy forest, wooden bridges and a lookout tower built in 1934. On a clear day the view reaches the ocean, although clear days are uncommon.", "A locked cabin with a desk, a chair and an excellent view. It feels like a room whose owner has just gone to look at the sky."],
    ["July and August, which are the driest months. Visitors should start early and return before dark.", "Be down by 6:00 p.m. It is not dangerous to stay, but it is somebody’s place of work."],
    ["Waterproof clothing, sturdy boots, food and a map. Phones do not work on most of the trail.", "Whatever was recommended yesterday evening. It has been known to mention socks."]
  ],
  "quill-flat": [
    ["Take the paved county road, then follow the signs for nine miles. The last two miles are gravel and are suitable for most vehicles in dry weather.", "Nine miles, or a little more. Signs are moved each spring, to keep up."],
    ["Ten spaces beside the marker. Visitors should make a note of where they have parked.", "Ten spaces. The marker is in the middle of them this year. Drive around it, and do not suggest moving it."],
    ["Open desert with long views, desert plants and a granite boundary marker. There are no marked trails, and landmarks are few.", "A post, a great deal of sky and a faint feeling of being on a very slow ship. It is quite restful."],
    ["November to March, when days are mild. Summer visits are not recommended because of the heat.", "Any time. It has moved in every season, always at night, and it has never spilled anything."],
    ["At least one gallon of water for each person, sun protection, a full tank of fuel and a paper map.", "A star chart. It is the only map of the area that has stayed correct."]
  ],
  "lake-ansel": [
    ["The boat landing is on a county road, four miles north of the nearest village, and is cleared of snow each morning.", "Four miles north of the village. Stop at the store first. They will ask you to take something out to the shore, and it is polite to agree."],
    ["Free parking for twenty vehicles and trailers. In winter, visitors must not drive onto the ice.", "Twenty spaces, facing the lake. Leave the headlights off. It is not a signal, but it has been answered."],
    ["A quiet lake surrounded by pine forest. Loons can be heard in summer, and the northern lights are sometimes seen in winter.", "A small hut in the middle of the lake with smoke coming from the chimney. You will want to go out to it. Everyone does. It looks very warm."],
    ["June to September for boating and fishing. In winter, visitors may enjoy the view from the shore.", "The first morning of ice. Count your crew before you look through the binoculars, and then count the hands of cards."],
    ["Warm layers, waterproof boots and binoculars. A life jacket is required for each person in a boat.", "Coffee, firewood or a new deck of cards, to leave at the edge. Not a note."]
  ]
};
let mapChoice = "harrow";
function selectMapSite(id) {
  const title = document.querySelector("#map-title");
  if (!title) return;
  if (mapSites[id].clearedOnly && root.dataset.view !== "cleared") id = "harrow";
  mapChoice = id;
  const site = mapSites[id];
  const both = ([pub, int]) => `<span class="pub">${pub}</span><span class="int"> ${int}</span>`;
  document.querySelectorAll("[data-site]").forEach(el =>
    el.setAttribute("aria-pressed", String(el.dataset.site === id)));
  title.textContent = site.title;
  document.querySelector("#map-state").textContent = site.state;
  const status = document.querySelector("#map-status");
  status.innerHTML = both(site.status);
  status.classList.toggle("open", site.status[0].startsWith("Open"));
  document.querySelector("#map-desc").innerHTML = both(site.desc);
  document.querySelector("#map-facts").innerHTML = site.facts.map(([label, pub, int]) =>
    `<div><dt>${label}</dt><dd>${both([pub, int])}</dd></div>`).join("");
  document.querySelector("#visit-title").textContent = site.title;
  document.querySelector("#map-visit").innerHTML = visitLabels.map((label, i) =>
    `<li><h3>${label}</h3><p>${both(mapVisits[id][i])}</p></li>`).join("");
  document.querySelector("#map-link").innerHTML = site.file
    ? `<a class="button" href="${site.file}">Open the case file</a>`
    : both(["No records have been released for this location.", "File held by Field Operations. Not for release."]);
}
// On a phone the details are below the list, so choosing a location moves down to them.
function pickMapSite(id) {
  selectMapSite(id);
  const panel = document.querySelector("#map-panel");
  if (panel.getBoundingClientRect().top > innerHeight * .6) panel.scrollIntoView();
}
document.querySelectorAll("[data-site]").forEach(el => {
  el.addEventListener("click", () => pickMapSite(el.dataset.site));
  if (el.tagName !== "BUTTON") el.addEventListener("keydown", event => {
    if (event.key !== "Enter" && event.key !== " ") return;
    event.preventDefault();
    pickMapSite(el.dataset.site);
  });
});
viewButton.addEventListener("click", () => selectMapSite(mapChoice));
selectMapSite(mapChoice);

// Small-screen menu. Without JavaScript the links are always shown (the "js" class is set in <head>).
const menuButton = document.querySelector(".menu");
function setMenu(open) {
  menuButton.setAttribute("aria-expanded", String(open));
  root.classList.toggle("menu-open", open);
}
menuButton.addEventListener("click", () => setMenu(menuButton.getAttribute("aria-expanded") !== "true"));
// The arrow beside each heading opens the links under it. One list is open at a time.
const moreButtons = document.querySelectorAll(".more");
function openMore(button) {
  moreButtons.forEach(b => b.setAttribute("aria-expanded", String(b === button)));
}
document.querySelector("#menu-links").addEventListener("click", event => {
  const button = event.target.closest(".more");
  if (button) openMore(button.getAttribute("aria-expanded") === "true" ? null : button);
  else if (event.target.closest("a")) { openMore(null); setMenu(false); }
});
document.addEventListener("click", event => {
  if (!event.target.closest("#menu-links")) openMore(null);
});
document.addEventListener("keydown", event => {
  const open = document.querySelector(".more[aria-expanded=true]");
  if (event.key === "Escape" && open) { openMore(null); open.focus(); return; }
  if (event.key === "Escape" && root.classList.contains("menu-open")) { setMenu(false); menuButton.focus(); }
});

// Site search. search.html loads search-index.js, which holds the text of every page.
// Only the text for the current view is searched, so public results reveal nothing.
const siteInput = document.querySelector("#site-q");
function runSearch(query) {
  const list = document.querySelector("#search-results");
  if (list) root.classList.add("show-search");
  if (!list || typeof searchIndex === "undefined") return;
  const count = document.querySelector("#search-count");
  const terms = query.toLowerCase().split(/\s+/).filter(Boolean);
  list.replaceChildren();
  list.dataset.query = query;
  if (!terms.length) {
    count.textContent = "Enter a name, place, office or case number in the search box.";
    return;
  }
  const view = root.dataset.view === "cleared" ? "int" : "pub";
  const hits = searchIndex.map(page => {
    const head = `${page.title} ${page.kind}`.toLowerCase();
    const body = `${page[view]} ${page[view + "Facts"]}`.toLowerCase();
    if (!terms.every(term => head.includes(term) || body.includes(term))) return null;
    const score = terms.reduce((sum, term) =>
      sum + (head.includes(term) ? 20 : 0) + Math.min(body.split(term).length - 1, 5), page.kind === "Page" ? 0 : 5);
    return { page, score };
  }).filter(Boolean).sort((a, b) => b.score - a.score);
  // The end of the trail to the hidden file. See tools/hiddenfile.py.
  if (view === "int" && query.toLowerCase().replace(/[^a-z]+/g, " ").trim() === "one last reading")
    hits.unshift({ page: { url: "file-74-007.html", title: "No title", kind: "This result is not in the index", int: "One folder. One card." } });
  count.textContent = hits.length
    ? `${hits.length} ${hits.length === 1 ? "result" : "results"} for “${query.trim()}”`
    : `No results for “${query.trim()}”. The Department can neither confirm nor deny that such records exist.`;
  for (const { page } of hits) {
    const item = document.createElement("li");
    const link = document.createElement("a");
    link.href = page.url;
    link.textContent = page.title;
    const kind = document.createElement("p");
    kind.className = "meta";
    kind.textContent = page.kind;
    item.append(link, kind, excerpt(page[view], terms));
    list.append(item);
  }
}
// The query goes after a # so that it stays in the browser and is never sent to the server.
document.querySelector(".sitesearch").addEventListener("submit", event => {
  event.preventDefault();
  location.href = "search.html#q=" + encodeURIComponent(siteInput.value);
});
// A short passage around the first match, with matches marked.
function excerpt(text, terms) {
  const lower = text.toLowerCase();
  const found = terms.map(term => lower.indexOf(term)).filter(at => at >= 0);
  const at = found.length ? Math.min(...found) : 0;
  let start = Math.max(0, text.lastIndexOf(". ", at) + 1);
  if (at - start > 120) start = text.indexOf(" ", at - 60);
  if (start) start++;
  let end = Math.min(text.length, start + 190);
  if (end < text.length) end = text.lastIndexOf(" ", end);
  const passage = (start ? "… " : "") + text.slice(start, end) + (end < text.length ? " …" : "");
  const safe = terms.map(term => term.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
  const p = document.createElement("p");
  passage.split(new RegExp(`(${safe.join("|")})`, "gi")).forEach((part, i) => {
    if (i % 2 === 0) { p.append(part); return; }
    const mark = document.createElement("mark");
    mark.textContent = part;
    p.append(mark);
  });
  return p;
}
if (document.querySelector("#search-results")) {
  const readQuery = () => {
    const query = new URLSearchParams(location.hash.slice(1)).get("q") ||
      new URLSearchParams(location.search).get("q") || "";
    if (query) siteInput.value = query;
    runSearch(query);
  };
  readQuery();
  addEventListener("hashchange", readQuery);
  viewButton.addEventListener("click", () =>
    runSearch(document.querySelector("#search-results").dataset.query || ""));
}

// The sign-out card in the hidden file shows the visitor's own date. It is not saved.
const today = document.querySelector("#today");
if (today) today.textContent = new Date().toLocaleDateString("en-US", { year: "numeric", month: "long", day: "numeric" });

// "View the complete copy" on public case files switches to the cleared view.
document.querySelectorAll(".clearlink").forEach(button => button.addEventListener("click", () => {
  viewButton.click();
  viewButton.focus();
  scrollTo(0, 0);
}));
