// Pure policy decisions; the host must verify observations and execute authorized actions.
function nonblank(x){return typeof x==="string"&&x.trim().length>0}

function list(x){return Array.isArray(x)&&x.length>0&&x.every(nonblank)&&new Set(x).size===x.length}

function integrationDecision(x){
 if(!x||!nonblank(x.repo)||!Array.isArray(x.capabilities))return "reconcile";
 const requirements={read:["read"],checkpoint:["read","write","cas"],merge:["read","merge"],delete:["read","delete"],handoff:["codex"],release:["read","release"]};
 if(!Object.hasOwn(requirements,x.operation))return "reconcile";
 if(!requirements[x.operation].every(k=>x.capabilities.includes(k)))return "blocked-capability";
 if(x.operation==="read")return "allow";
 if(x.authorized!==true)return "blocked-approval";
 if(x.priorOutcome==="unknown"||!nonblank(x.branch)||!nonblank(x.candidate)||x.observedHead!==x.candidate)return "reconcile";
 const protectedBranch=["main","develop",x.defaultBranch].includes(x.branch);
 const approval=()=>x.approval?.operation===x.operation&&x.approval.repo===x.repo&&x.approval.candidate===x.candidate&&nonblank(x.target)&&x.approval.target===x.target;
 switch(x.operation){
 case "checkpoint":
  if(protectedBranch||x.protected!==false||!nonblank(x.defaultBranch))return "blocked-protected";
  return x.expectedHead===x.observedHead?"allow":"reconcile";
 case "merge":
  if(x.prOpen!==true||x.prHead!==x.candidate||x.verifiedCandidate!==x.candidate||!nonblank(x.prBase)||x.prBase!==x.target)return "reconcile";
  if(!nonblank(x.expectedTargetHead)||!nonblank(x.observedTargetHead)||x.expectedTargetHead!==x.observedTargetHead)return "reconcile";
  if(x.requiredChecksPassed!==true||x.checksSourceHead!==x.candidate||x.checksTargetHead!==x.observedTargetHead)return "blocked-checks";
  if(!approval()||x.approval.targetHead!==x.observedTargetHead)return "blocked-approval";
  const safety=x.mergeSafety;
  const capability=safety?.mode==="atomic-source-target"?"merge-source-target-cas":safety?.mode==="coordinated"?"merge-coordination":null;
  if(!capability||!x.capabilities.includes(capability)||safety.verified!==true||!nonblank(safety.reference)||safety.repo!==x.repo||safety.sourceHead!==x.candidate||safety.target!==x.target||safety.targetHead!==x.observedTargetHead)return "blocked-capability";
  return "allow";
 case "delete":
  if(protectedBranch||x.protected!==false||!nonblank(x.defaultBranch))return "blocked-protected";
  if(x.prMerged!==true||x.aheadBy!==0||x.openPrUsesBranch!==false)return "blocked-unmerged";
  return x.mergedHead===x.observedHead&&nonblank(x.target)&&x.target!==x.branch?"allow":"reconcile";
 case "handoff":
  if(x.executorConfirmed!==true||x.environmentConfirmed!==true)return "blocked-capability";
  return x.checkpointVerified===true&&nonblank(x.taskId)&&list(x.scope)&&list(x.criteria)?"allow":"reconcile";
 case "release":
  if(x.verifiedCandidate!==x.candidate)return "reconcile";
  if(x.requiredChecksPassed!==true||x.releaseGatesPassed!==true)return "blocked-checks";
  return approval()?"allow":"blocked-approval";
 }
 return "reconcile";
}

export { integrationDecision };
