// Pure preflight policy, not a runtime security boundary. Caller verifies all observations.
function privacyDecision(x){
 if(!x||!["visual-start","visual-cleanup","diagnostic-read","diagnostic-share","distribution"].includes(x.operation))return "reconcile";
 if(x.authorized!==true)return "blocked-approval";
 if(x.operation==="diagnostic-read"||x.operation==="diagnostic-share")return "blocked-privacy";
 if(x.operation==="distribution")return x.rightsVerified===true&&x.exclusionsVerified===true&&x.noticesVerified===true&&x.archiveVerified===true?"allow":"blocked-rights";
 if(x.runtimeVerified!==true)return "blocked-capability";
 if(x.operation==="visual-start")return x.loopbackVerified===true&&x.externalTrafficDisabled===true&&x.sessionKeyProtected===true&&x.scopeVerified===true?"allow":"blocked-privacy";
 if(x.operation==="visual-cleanup")return x.canonicalPathVerified===true&&x.ownedProcessVerified===true&&x.sessionScopeVerified===true?"allow":"blocked-privacy";
 return "reconcile";
}

export { privacyDecision };
