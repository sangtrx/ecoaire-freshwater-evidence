(() => {
  "use strict";
  const lensInfo = {
    H: ["Hypothesis", "H · What claim did this paper actually make or test?"],
    O: ["Operationalization", "O · What was manipulated or measured, and how was the outcome defined?"],
    C: ["Context", "C · Which ecosystems, conditions, and design dependencies matter?"],
    E: ["Evidence", "E · What direction is warranted for this measured outcome?"]
  };
  const state = {facet:"H",axis:"measurement",filter:"all",data:null};
  const byId = (id) => document.getElementById(id);
  function el(tag,css,text){
    const node=document.createElement(tag);
    if(css) node.className=css;
    if(text!==undefined) node.textContent=text;
    return node;
  }
  function externalLink(text,url,css){
    const a=el("a",css,text);
    a.href=url; a.target="_blank"; a.rel="noopener noreferrer";
    return a;
  }
  const paperLink = (study,pin) => study.pdf+"#page="+pin.page;
  function renderStudy(study,index){
    const card=el("article","study-card");
    const top=el("div","study-top");
    top.append(el("span","study-no",String(index+1).padStart(2,"0")),el("span","study-phase",study.phase));
    card.append(top);
    const title=el("h3","study-title");title.append(externalLink(study.short, "https://doi.org/"+study.doi));
    card.append(title,el("p","study-meta",study.authors+" · "+study.year+" · "+study.journal));
    card.append(el("p","study-taxon",study.taxon));
    card.append(el("hr","card-divider"));
    card.append(el("div","facet-tag",state.facet+" — "+lensInfo[state.facet][0]));
    card.append(el("p","facet-text",study[state.facet]));
    const dual=el("div","dual-label");
    const code=el("div","source-tag");
    code.append(document.createTextNode("Expert-annotated: "));
    const strong=el("strong","",study.expert.label+" · Excel row "+study.expert.row);
    code.append(strong);
    dual.append(code);
    const adjudication=el("div","current-reading "+study.directionClass);
    adjudication.append(el("span","dot "+study.directionClass),el("span","", "Current reading: "+study.direction));
    dual.append(adjudication);
    card.append(dual);
    const details=el("details","card-details");
    details.append(el("summary","", "Critical limitations ("+study.caveats.length+")"));
    const list=el("ul");
    study.caveats.forEach((text) => list.append(el("li","",text)));
    details.append(list);card.append(details);
    const sources=el("div","card-source");
    sources.append(el("small","", "ORIGINAL PAPER · "+state.facet+" SOURCE PINS"));
    study.pins.filter((pin)=>pin.facet===state.facet).forEach((pin)=>{
      sources.append(externalLink(pin.printed+" · "+pin.section+" ↗",paperLink(study,pin),"pinned-link"));
    });
    card.append(sources);
    return card;
  }
  function renderCards(){
    const container=byId("studyCards");
    container.replaceChildren();
    state.data.studies.forEach((paper,index)=>container.append(renderStudy(paper,index)));
    container.setAttribute("aria-busy","false");
    byId("facetHelper").textContent=lensInfo[state.facet][1];
    document.querySelectorAll("[data-facet]").forEach((button)=>{
      const active=button.dataset.facet===state.facet;
      button.classList.toggle("is-active",active);
      button.setAttribute("aria-pressed",String(active));
    });
  }
  function renderAxis(){
    const root=byId("axisContent");
    root.replaceChildren();
    const studies=state.data.studies;
    const content=state.axis==="measurement"?[
      {title:"01 / Nutrient gradient",heading:"Shannon diversity & detection",body:"Lennon (2003): nutrients are experimentally assigned; native diversity, biomass and identity are measured; invader presence is a repeated-sample endpoint."},
      {title:"02 / Food-web depletion",heading:"Community richness & establishment",body:"Dzialowski (2007): native food-web treatments change both richness and biomass; establishment requires final density above the initial inoculation."},
      {title:"03 / Fish richness",heading:"Catch dominance & growth",body:"Gu (2014): field catch-mass ratios and two-week tilapia growth; the experimental 1–5 species include the invader itself."}
    ]:[
      {title:"01 / Conditional test",heading:"Trophic-state mechanism",body:"Lennon (2003) mainly predicts a nutrient effect on an invasion attempt. Biotic resistance appears as an explanation via associated diversity and species composition."},
      {title:"02 / Establishment barrier",heading:"Resident-community resistance",body:"Dzialowski (2007) directly asks if a better populated resident food web prevents an introduced zooplankter from persisting and increasing."},
      {title:"03 / Extended meaning",heading:"After establishment",body:"Gu (2014) explicitly shifts to whether native diversity constrains an invader that is already established, rather than whether it can establish."}
    ];
    content.forEach((row)=>{
      const item=el("article","axis-item");
      item.append(el("span","",row.title),el("h3","",row.heading),el("p","",row.body));root.append(item);
    });
    root.append(el("p","axis-conclusion",state.axis==="measurement"
      ?"Measurement differences: diversity indices, food-web composition, establishment threshold, relative catch, and fish growth are not interchangeable outcomes."
      :"Meaning difference: prevention of establishment (2003/2007) vs containment of an already established invader (2014). The original Hi-K wording does not prescribe one shared operational endpoint."));
    document.querySelectorAll("[data-axis]").forEach((button)=>{
      const active=button.dataset.axis===state.axis;
      button.classList.toggle("is-active",active);
      button.setAttribute("aria-pressed",String(active));
    });
  }
  function renderPins(){
    const holder=byId("pinList");holder.replaceChildren();
    let count=0;
    state.data.studies.filter((s)=>state.filter==="all"||s.id===state.filter).forEach((study)=>{
      study.pins.filter((pin)=>pin.facet===state.facet).forEach((pin)=>{
        count++;
        const article=el("article","source-item");
        article.append(el("div","source-code",pin.facet));
        const middle=el("div");middle.append(el("h3","",study.authors+" ("+study.year+") · "+pin.section));
        middle.append(el("p","",pin.printed+" · "+pin.locator));
        article.append(middle);
        article.append(externalLink("View original PDF ↗",paperLink(study,pin)));
        holder.append(article);
      });
    });
    byId("pinCount").textContent=count+" exact source locations · "+lensInfo[state.facet][0];
  }
  function renderAll(){renderCards();renderAxis();renderPins();}
  async function load(){
    try {
      const response=await fetch("./data/evidence.json",{cache:"no-store"});
      if(!response.ok) throw new Error("HTTP "+response.status);
      const d=await response.json();
      if(!d.studies||d.studies.length!==3||!d.hypothesis||!d.studies.every((s)=>["H","O","C","E"].every((k)=>s[k]))) throw new Error("Incomplete evidence manifest");
      state.data=d;
      byId("hypothesisText").textContent=d.hypothesis.exact_text;
      byId("hikLink").href=d.hypothesis.url;
      d.studies.forEach((s)=>{const opt=el("option","",s.authors+" ("+s.year+")");opt.value=s.id;byId("sourceStudy").append(opt);});
      document.querySelectorAll("[data-facet]").forEach((b)=>b.addEventListener("click",()=>{state.facet=b.dataset.facet;renderCards();renderPins();}));
      document.querySelectorAll("[data-axis]").forEach((b)=>b.addEventListener("click",()=>{state.axis=b.dataset.axis;renderAxis();}));
      byId("sourceStudy").addEventListener("change",(e)=>{state.filter=e.target.value;renderPins();});
      renderAll();
    } catch(err) {
      const box=byId("studyCards");box.setAttribute("aria-busy","false");box.replaceChildren(el("p","", "Unable to load the evidence manifest: "+err.message+". Open via an HTTP server, not a local file."));
      byId("pinCount").textContent="Source references unavailable until data loads.";
      console.error("EcoAIRE evidence load failed",err);
    }
  }
  load();
})();