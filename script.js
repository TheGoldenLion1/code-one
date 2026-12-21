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
