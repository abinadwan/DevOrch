// Pure planning decisions: caller verifies inputs and runs actual checks.
function nonempty(s){return typeof s==="string"&&s.trim().length>0}

function listOfNames(a){return Array.isArray(a)&&a.every(nonempty)&&new Set(a).size===a.length}

function planTests(input){
 const stop=reason=>({status:"reconcile",reason});
 if(!input||input.diffVerified!==true||input.graphComplete!==true||!nonempty(input.candidate)||!nonempty(input.baseline))return stop("unverified-impact");
 if(!Array.isArray(input.units)||!listOfNames(input.changed)||!Array.isArray(input.checks)||!Array.isArray(input.evidence)||!input.executors||typeof input.uiChanged!=="boolean")return stop("invalid-input");
 if(!["chatgpt","codex","human"].every(k=>listOfNames(input.executors[k])))return stop("invalid-executors");
 const map=new Map();
 for(const u of input.units){if(!u||!nonempty(u.id)||map.has(u.id)||!listOfNames(u.deps))return stop("invalid-unit");map.set(u.id,u)}
 if(input.changed.some(x=>!map.has(x))||input.units.some(x=>x.deps.some(d=>!map.has(d))))return stop("unknown-unit");
 const marks=new Map();
 function visit(id){if(marks.get(id)===1)return false;if(marks.get(id)===2)return true;marks.set(id,1);if(!map.get(id).deps.every(visit))return false;marks.set(id,2);return true}
 if(!input.units.every(u=>visit(u.id)))return stop("dependency-cycle");
 const affected=new Set(input.changed);
 let grew=true;while(grew){grew=false;for(const u of input.units)if(!affected.has(u.id)&&u.deps.some(d=>affected.has(d))){affected.add(u.id);grew=true}}
 const seen=new Set();
 for(const c of input.checks){if(!c||!nonempty(c.id)||seen.has(c.id)||!listOfNames(c.units)||!c.units.length||c.units.some(u=>!map.has(u))||typeof c.required!=="boolean"||!["automated","human"].includes(c.kind)||!listOfNames(c.needs)||!c.needs.length||!nonempty(c.fingerprint))return stop("invalid-check");seen.add(c.id)}
 const localeIds=new Set();
 if(input.uiChanged){
  if(!listOfNames(input.locales)||!input.locales.length||!listOfNames(input.rtlLocales)||input.rtlLocales.some(l=>!input.locales.includes(l)))return stop("locale-coverage");
  if(!listOfNames(input.uiUnits)||!input.uiUnits.length||input.uiUnits.some(u=>!affected.has(u)))return stop("locale-coverage");
  const requireCoverage=(u,pred)=>{const matches=input.checks.filter(c=>c.required&&c.units.includes(u)&&pred(c));for(const c of matches)localeIds.add(c.id);return matches.length>0};
  const categories=["error","loading","empty","placeholders","plurals","accessibility","layout"];
  const optional=new Set(categories.slice(0,5));
  if(!Array.isArray(input.uiApplicability)||input.uiApplicability.length!==input.uiUnits.length||new Set(input.uiApplicability.map(a=>a?.unit)).size!==input.uiUnits.length)return stop("locale-coverage");
  for(const u of input.uiUnits){
   const a=input.uiApplicability.find(x=>x?.unit===u),na=a?.notApplicable;
   if(!na||typeof na!=="object"||Array.isArray(na)||Object.entries(na).some(([k,v])=>!optional.has(k)||!nonempty(v?.reason)||!nonempty(v?.reference)))return stop("locale-coverage");
   const required=categories.filter(k=>!Object.hasOwn(na,k));
   if(!input.locales.every(l=>requireCoverage(u,c=>c.locale===l)&&required.every(k=>requireCoverage(u,c=>c.locale===l&&Array.isArray(c.localization)&&c.localization.includes(k))))||!requireCoverage(u,c=>c.coverage==="live-switch")||!requireCoverage(u,c=>c.coverage==="no-hardcoded-strings")||(input.rtlLocales.length>0&&!requireCoverage(u,c=>c.coverage==="rtl-ltr")))return stop("locale-coverage");
  }
 }
 if([...affected].some(u=>!input.checks.some(c=>c.required&&c.units.includes(u))))return stop("uncovered-impact");
 const run=[],reuse=[],blocked=[];
 for(const c of input.checks){
  const impacted=c.units.some(u=>affected.has(u))||localeIds.has(c.id);
  if(!c.required&&!impacted)continue;
  const relevant=input.evidence.filter(e=>e&&e.check===c.id&&[input.baseline,input.candidate].includes(e.candidate)&&e.fingerprint===c.fingerprint);
  const current=relevant.filter(e=>e.candidate===input.candidate);
  const reusable=current.length>0?current.every(e=>e.result==="pass"&&nonempty(e.reference)):!impacted&&relevant.length>0&&relevant.every(e=>e.result==="pass"&&nonempty(e.reference));
  if(reusable){reuse.push(c.id);continue}
  const available=k=>c.needs.every(n=>input.executors[k].includes(n));
  const owner=c.kind==="human"?(available("human")?"human":null):(["chatgpt","codex"].find(available)??null);
  if(owner)run.push([c.id,owner]);else blocked.push(c.id);
 }
 return {status:blocked.length?"blocked":"ready",impacted:input.units.filter(u=>affected.has(u.id)).map(u=>u.id),run,reuse,blocked};
}

export { planTests };
