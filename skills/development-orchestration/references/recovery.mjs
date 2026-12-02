// Pure recovery decisions; caller owns storage, authority and actual CAS.
function canonical(value) {
 if (Array.isArray(value)) return "["+value.map(canonical).join(",")+"]";
 if (value!==null&&typeof value==="object") return "{"+Object.keys(value).sort().map(k=>JSON.stringify(k)+":"+canonical(value[k])).join(",")+"}";
 return JSON.stringify(value);
}

function validIdentity(v){return typeof v==="string"&&v.trim().length>0}

function completeEvidence(t){
 if(!validIdentity(t.candidate)||t.evidenceCurrent!==true||!Array.isArray(t.evidence))return false;
 return t.criteria.every(c=>{
  const entries=t.evidence.filter(e=>e&&e.criterion===c&&e.candidate===t.candidate);
  if(!entries.length||entries.some(e=>!validIdentity(e.reference)||!validIdentity(e.environment)||!["current","superseded"].includes(e.state)||!["pass","fail","unknown","blocked","partial","skipped"].includes(e.result))||new Set(entries.map(e=>e.reference)).size!==entries.length)return false;
  const current=entries.filter(e=>e.state==="current");
  if(!current.length||current.some(e=>e.result!=="pass"))return false;
  return entries.filter(e=>e.state==="superseded").every(e=>e.supersessionVerified===true&&validIdentity(e.supersessionReference)&&current.some(n=>n.reference===e.supersededBy));
 });
}

function validEffects(t){
 const e=t.effects;
 if(!e||typeof e!=="object"||Array.isArray(e))return false;
 if(e.state==="clear")return Object.keys(e).length===1;
 if(e.state==="pending")return validIdentity(e.attemptId)&&["IN_PROGRESS","BLOCKED"].includes(t.status);
 if(e.state==="reconciled")return validIdentity(e.attemptId)&&validIdentity(e.reference)&&e.verified===true&&e.dispositionAuthorized===true;
 return false;
}

function eligibleState(tasks){
 if(!Array.isArray(tasks))return {ok:false,reason:"invalid-tasks"};
 const map=new Map();const validStates=["PLANNED","IN_PROGRESS","BLOCKED","VERIFIED","ACCEPTED"];
 for(const t of tasks){
  if(!t||!validIdentity(t.id)||map.has(t.id)||!validStates.includes(t.status)||!Array.isArray(t.dependencies)||new Set(t.dependencies).size!==t.dependencies.length||!validIdentity(t.owner)||!Array.isArray(t.scope)||!t.scope.length||!t.scope.every(validIdentity)||!Array.isArray(t.criteria)||!t.criteria.length||!t.criteria.every(validIdentity)||new Set(t.criteria).size!==t.criteria.length)return {ok:false,reason:"invalid-task"};
  if(!validEffects(t))return {ok:false,reason:"invalid-effects"};
  map.set(t.id,t);
 }
 for(const t of tasks)if(t.dependencies.some(d=>!map.has(d)))return {ok:false,reason:"missing-dependency"};
 const colors=new Map();function visit(id){if(colors.get(id)===1)return false;if(colors.get(id)===2)return true;colors.set(id,1);for(const d of map.get(id).dependencies)if(!visit(d))return false;colors.set(id,2);return true}
 for(const t of tasks)if(!visit(t.id))return {ok:false,reason:"dependency-cycle"};
 const completed=new Set();
 function check(id){if(completed.has(id))return true;const t=map.get(id);if(!["VERIFIED","ACCEPTED"].includes(t.status)||!completeEvidence(t))return false;if(t.status==="ACCEPTED"&&!(t.approval&&t.approval.authorized===true&&t.approval.candidate===t.candidate&&validIdentity(t.approval.reference)))return false;if(!t.dependencies.every(check))return false;completed.add(id);return true}
 for(const t of tasks)if(["VERIFIED","ACCEPTED"].includes(t.status)&&!check(t.id))return {ok:false,reason:"stale-or-incomplete-evidence",task:t.id};
 const active=tasks.filter(t=>t.status==="IN_PROGRESS"||t.effects.state==="pending");
 if(active.length>1)return {ok:false,reason:"multiple-active-tasks"};
 if(active.length&& !active[0].dependencies.every(d=>completed.has(d)))return {ok:false,reason:"active-dependency-unmet"};
 const pending=active.find(t=>t.effects.state==="pending");
 return {ok:true,completed:[...completed],active:active[0]?.id??null,pending:pending?.id??null,next:pending?null:active[0]?.id??tasks.find(t=>t.status==="PLANNED"&&t.dependencies.every(d=>completed.has(d)))?.id??null};
}

function validateCheckpoint(c){
 if(c?.schemaVersion===1)return {ok:false,reason:"legacy-checkpoint"};
 if(!c||c.schemaVersion!==2||!Number.isSafeInteger(c.revision)||c.revision<1||c.previousRevision!==c.revision-1||!["project","branch","candidate","worktreeFingerprint","nextAction","timestamp"].every(k=>validIdentity(c[k]))||!Number.isFinite(Date.parse(c.timestamp))||typeof c.dirty!=="boolean"||typeof c.dirtyRecoverable!=="boolean")return {ok:false,reason:"invalid-checkpoint"};
 if(c.dirty&&!c.dirtyRecoverable)return {ok:false,reason:"unsaved-work"};
 const result=eligibleState(c.tasks);
 if(!result.ok)return result;
 if(c.activeTask!==result.active)return {ok:false,reason:"active-task-mismatch"};
 return result;
}

function decideResume(input){
 if(!input||input.readVerified!==true||input.writePending!==false)return {decision:"reconcile",reason:"checkpoint-unverified-or-write-unknown"};
 const c=input.checkpoint,o=input.observed;const v=validateCheckpoint(c);
 if(!v.ok)return {decision:"reconcile",reason:v.reason};
 if(!o||!["project","branch","candidate","worktreeFingerprint","dirty"].every(k=>o[k]===c[k]))return {decision:"reconcile",reason:"workspace-mismatch"};
 if(v.pending)return {decision:"blocked",reason:"unresolved-effects",task:v.pending};
 if(v.next)return {decision:"resume",task:v.next};
 if(v.completed.length===c.tasks.length)return {decision:"complete"};
 return {decision:"blocked",reason:"no-eligible-task"};
}

function decideWrite(input){
 if(!input||input.storageAvailable!==true)return {decision:"handoff"};
 if(input.previousWriteUnknown!==false||input.actualRevisionKnown!==true)return {decision:"reconcile"};
 if(!Number.isSafeInteger(input.expectedRevision)||input.expectedRevision<0||input.actualRevision!==input.expectedRevision)return {decision:"conflict"};
 const c=input.next;const v=validateCheckpoint(c);
 if(!v.ok||c.previousRevision!==input.expectedRevision)return {decision:"reject",reason:v.ok?"revision-mismatch":v.reason};
 if(input.previousReadVerified!==true)return {decision:"reconcile"};
 if(input.expectedRevision===0){
  if(input.previous!==null||input.creationAuthorized!==true)return {decision:"reconcile"};
 }else{
  const prev=input.previous;
  const pv=validateCheckpoint(prev);
  if(!pv.ok||prev.revision!==input.expectedRevision||prev.project!==c.project||prev.branch!==c.branch)return {decision:"reconcile"};
  if(pv.pending){
   const a=prev.tasks.find(t=>t.id===pv.pending),b=c.tasks.find(t=>t.id===a.id);
   const sameTask=b&&["owner","scope","criteria","dependencies"].every(k=>canonical(a[k])===canonical(b[k]));
   const sameAttempt=sameTask&&b.effects.attemptId===a.effects.attemptId;
   if(!sameAttempt||!["pending","reconciled"].includes(b.effects.state))return {decision:"reject",reason:"unresolved-effects"};
   if(b.effects.state==="pending"&&(c.candidate!==prev.candidate||c.worktreeFingerprint!==prev.worktreeFingerprint))return {decision:"reject",reason:"unresolved-effects"};
  }
 }
 return {decision:"write-with-cas"};
}

function verifyReadback(expected,actual){
 const v=validateCheckpoint(expected);
 return v.ok&&canonical(expected)===canonical(actual);
}

export { eligibleState, validateCheckpoint, decideResume, decideWrite, verifyReadback };
