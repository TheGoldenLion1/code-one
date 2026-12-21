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
    : "No records match. This is not an admission that such records exist.";
}
search?.addEventListener("input", filterRecords);
kind?.addEventListener("change", filterRecords);
filterRecords();

// Report form: everything happens in the page; nothing is sent or stored.
const findings = {
  light: ["The planet Venus.", "Possible aperture. Do not let the witness return after dark."],
  sound: ["Wind moving through rock formations.", "Matches the 1962 recording. Send Field Operations."],
  object: ["Discarded mining equipment.", "Recovery team dispatched. The object must not be photographed twice."],
  animal: ["A bison.", "Not a bison. Bison do not wait for you to finish speaking."],
  time: ["Mild dehydration. Please drink water.", "Temporal displacement. Ask the witness what year they arrived."]
};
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
  list.replaceChildren(...seen.map(key => {
    const li = document.createElement("li");
    ["pub", "int"].forEach((name, i) => {
      const span = document.createElement("span");
      span.className = name;
      span.textContent = findings[key][i];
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

// Map page. Each pair is [public text, cleared text].
const mapSites = {
  harrow: {
    title: "Harrow Basin", state: "Wyoming", file: "case-harrow-basin.html",
    status: ["Closed until further notice", "Active containment. Reopened March 9."],
    desc: ["Trail maintenance. Visitors may notice temporary fencing and a low hum from equipment.",
      "There is no equipment. The hum rises in pitch when people approach. Keep 400 yards clear."]
  },
  lantern: {
    title: "Lantern Caves", state: "New Mexico", file: "case-lantern-caves.html",
    status: ["Lower level closed", "Active containment. One person unaccounted for."],
    desc: ["Bat roosting season. The upper galleries remain open for guided tours.",
      "The lower level is eleven feet deeper than it was in the 1974 survey. Do not bring measuring equipment."]
  },
  "cold-ferry": {
    title: "Cold Ferry Wildlife Refuge", state: "Alaska", file: "case-cold-ferry.html",
    status: ["Closed to aircraft", "Active containment. Object still in place."],
    desc: ["Protected bird nesting area. Please observe the posted flight ceiling.",
      "A dark metal sphere has hung here at 900 feet since 1951. It casts no shadow, and birds avoid it."]
  },
  "saint-orrin": {
    title: "Saint Orrin Overlook", state: "Utah", file: "case-saint-orrin.html",
    status: ["Open, daylight only", "Restricted. Annual check-ins continue."],
    desc: ["Uneven footing after sunset. Please return to your vehicle by dusk.",
      "After sunset the overlook faces a different valley. Count your party before you leave."]
  },
  lakebed: {
    title: "Dry lakebed", state: "Nevada", file: "case-lakebed-compass.html", clearedOnly: true,
    status: ["", "Recovery site. Item 88-014 contained."],
    desc: ["", "Edith Sorrel’s compass was found here in 1988, fourteen years after she signed it out. It points to whoever held it last."]
  }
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
  document.querySelector("#map-status").innerHTML = both(site.status);
  document.querySelector("#map-desc").innerHTML = both(site.desc);
  document.querySelector("#map-link").innerHTML = `<a class="button" href="${site.file}">Open the case file</a>`;
}
document.querySelectorAll("[data-site]").forEach(el => {
  el.addEventListener("click", () => selectMapSite(el.dataset.site));
  if (el.tagName !== "BUTTON") el.addEventListener("keydown", event => {
    if (event.key !== "Enter" && event.key !== " ") return;
    event.preventDefault();
    selectMapSite(el.dataset.site);
  });
});
viewButton.addEventListener("click", () => selectMapSite(mapChoice));
selectMapSite(mapChoice);
