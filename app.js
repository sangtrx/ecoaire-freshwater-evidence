(() => {
  "use strict";

  const lenses = {
    H: ["Hypothesis", "What did the authors predict, and why?"],
    O: ["Operationalization", "What changed in each tank, and how did the authors define success?"],
    C: ["Context", "Which features of the experiment limit the comparison?"],
    E: ["Evidence", "Which predictions did the results support?"]
  };
  const state = { facet: "E", axis: "measurement", filter: "all" };
  const byId = id => document.getElementById(id);
  let studies;

  function el(tag, css, text) {
    const node = document.createElement(tag);
    if (css) node.className = css;
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function link(text, url, css, description) {
    const a = el("a", css, text);
    a.href = url;
    a.target = "_blank";
    a.rel = "noopener noreferrer";
    if (description) a.setAttribute("aria-label", description);
    return a;
  }

  function markSelection(key) {
    document.querySelectorAll("[data-" + key + "]").forEach(button => {
      const active = button.dataset[key] === state[key];
      button.classList.toggle("is-active", active);
      button.setAttribute("aria-pressed", String(active));
    });
  }

  // A single pooled detection rate has no comparator. Only the other two
  // experiments supply group counts, each on its own within-study scale.
  function outcome(result) {
    const figure = el("figure", "outcome");
    figure.append(el("figcaption", "", result.label));
    if (result.percent !== undefined) {
      const line = el("div", "rate");
      line.append(el("strong", "", "≈" + result.percent + "%"), " of " + result.tanks + " inoculated tanks");
      figure.append(line);
    } else {
      for (const [group, count, total] of result.rows) {
        const line = el("div", "count");
        const track = el("span", "track");
        const fill = el("span");
        fill.style.width = (100 * count / total) + "%";
        track.setAttribute("aria-hidden", "true");
        track.append(fill);
        line.append(el("span", "", group), track, el("strong", "", count + "/" + total));
        figure.append(line);
      }
    }
    figure.append(el("small", "", result.note));
    return figure;
  }

  function citation(study, pin, short) {
    const description = study.authors + " (" + study.year + "), " + pin.printed + ", " + pin.section;
    return link(short ? pin.printed + " · " + pin.section : "Open PDF",
      study.pdf + "#page=" + pin.page, short ? "pinned-link" : "", short ? pin.printed + " · " + pin.section + " — " + study.authors + " (" + study.year + "), PDF" : "Open PDF — " + description);
  }

  function cardFor(study) {
    const card = el("article", "study-card");
    card.id = study.id;
    card.tabIndex = -1;
    const top = el("div", "study-top");
    top.append(el("span", "study-no", study.year), el("span", "study-phase", study.phase));
    const title = el("h3", "study-title");
    const paper = link(study.short, study.pdf, "", study.short + ". " + study.title + " (PDF, opens in a new tab)");
    paper.title = study.title + " (PDF)";
    title.append(paper);
    const meta = el("p", "study-meta", study.authors + " · ");
    meta.append(el("i", "", study.taxon));
    card.append(top, title, meta);
    if (state.facet === "E") card.append(outcome(study.result));

    const verdict = el("div", "dual-label " + study.evidence_label);
    verdict.append(el("strong", "current-reading", study.direction),
      el("p", "scope", study.causalScope));
    const expert = study.expert;
    const oldLabel = expert.row
      ? expert.label + " · row " + expert.row
      : expert.status || "No workbook entry";
    verdict.append(el("p", "source-tag", "Hi-Knowledge · " + oldLabel));
    const description = el("p", "facet-text", study[state.facet]);
    // Keep the selected question's answer first. In Evidence the chart leads.
    if (state.facet === "E") card.append(verdict, description);
    else card.append(description, verdict);

    const details = el("details", "card-details");
    details.append(el("summary", "", "Limits" + (study.derived ? " & reconstructed counts" : "")));
    const list = el("ul");
    for (const item of study.caveats) list.append(el("li", "", item));
    details.append(list);
    if (study.derived) {
      details.append(el("strong", "", "Exploratory calculation"));
      for (const paragraph of study.derived.split("\n\n")) {
        details.append(el("p", "", paragraph));
      }
      details.append(link("Treatment counts (CSV)", "data/petruzzella2018_treatments.csv"));
    }
    card.append(details);
    const sources = el("div", "card-source");
    sources.append(el("small", "", lenses[state.facet][0] + " · original PDF"));
    for (const pin of study.pins) {
      if (pin.facet === state.facet) sources.append(citation(study, pin, true));
    }
    card.append(sources);
    return card;
  }

  function renderAxis() {
    const root = byId("axisContent");
    root.replaceChildren();
    for (const study of studies) {
      const [heading, body] = study[state.axis];
      const item = el("article", "axis-item");
      item.append(el("span", "", study.year + " / " + study.phase),
        el("h3", "", heading), el("p", "", body));
      root.append(item);
    }
    const takeaway = state.axis === "measurement"
      ? "Sampling more water can reveal an invader that earlier samples missed. Requiring a population to exceed its starting density or a plant to attach to sediment changes what counts as success."
      : "Lennon measured diversity after changing nutrient supply. Dzialowski found lower establishment rates in restocked tanks and Petruzzella found lower attachment rates in planted tanks. None of these comparisons isolates the effect of species richness.";
    root.append(el("p", "axis-conclusion", takeaway));
    markSelection("axis");
  }

  function renderPins() {
    const container = byId("pinList");
    container.replaceChildren();
    for (const study of studies) {
      if (state.filter !== "all" && state.filter !== study.id) continue;
      for (const pin of study.pins) {
        if (pin.facet !== state.facet) continue;
        const row = el("article", "source-item");
        const middle = el("div");
        middle.append(el("h3", "", study.authors + " (" + study.year + ") · " + pin.section),
          el("p", "", pin.printed + " · " + pin.locator));
        row.append(el("div", "source-code", pin.facet), middle, citation(study, pin, false));
        container.append(row);
      }
    }
    const n = container.childElementCount;
    byId("pinCount").textContent = n + (n === 1 ? " source location" : " source locations") + " · " + lenses[state.facet][0];
  }

  function compare(facet) {
    state.facet = facet;
    byId("sourceFacet").value = facet;
    const cards = byId("studyCards");
    const expanded = new Set([...cards.querySelectorAll("details[open]")]
      .map(item => item.closest("article").id));
    cards.replaceChildren(...studies.map(cardFor));
    for (const id of expanded) byId(id).querySelector("details").open = true;
    byId("facetHelper").textContent = lenses[facet][1];
    markSelection("facet");
    renderPins();
  }

  function complete(study) {
    return study && /^https:\/\//.test(study.pdf) && study.doi?.startsWith("10.") &&
      study.direction && study.causalScope && study.expert && Array.isArray(study.caveats) &&
      study.measurement?.length === 2 && study.meaning?.length === 2 &&
      study.result?.label && (study.result.rows?.length || study.result.percent !== undefined) &&
      Object.keys(lenses).every(k => study[k]?.trim() &&
        study.pins.some(p => p.facet === k && p.page > 0 && p.section));
  }

  async function load() {
    const box = byId("studyCards");
    const controls = document.querySelectorAll("main button, main select");
    controls.forEach(c => c.disabled = true);
    try {
      const response = await fetch("./data/evidence.json", { cache: "no-store" });
      if (!response.ok) throw new Error("Unavailable");
      const data = await response.json();
      if (!data.hypothesis?.exact_text || data.studies?.length !== 3 ||
          !data.studies.every(complete) || new Set(data.studies.map(s => s.id)).size !== 3) {
        throw new Error("Incomplete study data");
      }
      studies = data.studies;
      byId("hypothesisText").textContent = data.hypothesis.exact_text;
      for (const s of studies) {
        byId("sourceStudy").add(new Option(s.authors + " (" + s.year + ")", s.id));
        const jump = el("a", "", String(s.year));
        jump.href = "#" + s.id;
        jump.setAttribute("aria-label", s.year + " · " + s.short);
        byId("studyNav").append(jump);
      }
      compare(state.facet);
      const initial = studies.find(s => "#" + s.id === location.hash);
      if (initial) byId(initial.id).scrollIntoView();
      renderAxis();
      document.querySelectorAll("[data-facet]").forEach(b => b.onclick = () => compare(b.dataset.facet));
      document.querySelectorAll("[data-axis]").forEach(b => b.onclick = () => {
        state.axis = b.dataset.axis;
        renderAxis();
      });
      byId("sourceFacet").onchange = e => compare(e.target.value);
      byId("sourceStudy").onchange = e => {
        state.filter = e.target.value;
        renderPins();
      };
      controls.forEach(c => c.disabled = false);
    } catch {
      const fallback = el("p", "load-error", "The study data could not be loaded. ");
      fallback.setAttribute("role", "alert");
      const retry = el("button", "axis-button", "Try again");
      retry.onclick = () => location.reload();
      fallback.append(retry, " or ", link("read the study notes",
        "https://github.com/sangtrx/ecoaire-freshwater-evidence/blob/main/docs/RESEARCH.md"), ".");
      box.replaceChildren(fallback);
    } finally {
      box.setAttribute("aria-busy", "false");
    }
  }

  load();
})();
