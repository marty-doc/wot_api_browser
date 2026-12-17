# gui.wgcg.clan.handlers runtime API

- Module: gui.wgcg.clan.handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:52Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### gui.wgcg.clan.handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AccountClanRatingsCtx", 
    "ClanRatingsCtx", 
    "ClanRequestHandlers", 
    "GetFrontsCtx", 
    "RequestHandlers", 
    "WebRequestDataType", 
    "items", 
    "partial"
  ]
}

### gui.wgcg.clan.handlers.AccountClanRatingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.AccountsInfoBaseCtx"
  ]
}

### gui.wgcg.clan.handlers.AccountClanRatingsCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.AccountClanRatingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.AccountClanRatingsCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.AccountClanRatingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.AccountClanRatingsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.AccountClanRatingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRatingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getClanIDs", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.clan.handlers.ClanRatingsCtx.getClanIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRatingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRatingsCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRatingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRatingsCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRatingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRatingsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRatingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_ClanRequestHandlers__acceptApplication", 
    "_ClanRequestHandlers__acceptInvite", 
    "_ClanRequestHandlers__accountApplications", 
    "_ClanRequestHandlers__createApplications", 
    "_ClanRequestHandlers__createInvites", 
    "_ClanRequestHandlers__declineApplication", 
    "_ClanRequestHandlers__declineInvite", 
    "_ClanRequestHandlers__declineInvites", 
    "_ClanRequestHandlers__doClanRequest", 
    "_ClanRequestHandlers__doFail", 
    "_ClanRequestHandlers__doTotalRequest", 
    "_ClanRequestHandlers__getAccountApplications", 
    "_ClanRequestHandlers__getAccountInvites", 
    "_ClanRequestHandlers__getClanAccounts", 
    "_ClanRequestHandlers__getClanApplications", 
    "_ClanRequestHandlers__getClanFavoriteAttributes", 
    "_ClanRequestHandlers__getClanGlobalMapStats", 
    "_ClanRequestHandlers__getClanInfo", 
    "_ClanRequestHandlers__getClanInvitations", 
    "_ClanRequestHandlers__getClanInvites", 
    "_ClanRequestHandlers__getClanMembers", 
    "_ClanRequestHandlers__getClanMembersRating", 
    "_ClanRequestHandlers__getClanRatings", 
    "_ClanRequestHandlers__getClansInfo", 
    "_ClanRequestHandlers__getGMFronts", 
    "_ClanRequestHandlers__getProvinces", 
    "_ClanRequestHandlers__getRecommendedClans", 
    "_ClanRequestHandlers__getStrongholdEventClanInfo", 
    "_ClanRequestHandlers__getStrongholdEventSettings", 
    "_ClanRequestHandlers__getStrongholdInfo", 
    "_ClanRequestHandlers__searchClans", 
    "_onClansReceived", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__acceptApplication

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__acceptInvite

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__accountApplications

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__createApplications

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__createInvites

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__declineApplication

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__declineInvite

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__declineInvites

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__doClanRequest

- Kind: method
- Signature: (self, ctx, callback, methodName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "methodName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__doFail

- Kind: method
- Signature: (self, ctx, reason, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "reason", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__doTotalRequest

- Kind: method
- Signature: (self, ctx, callback, methodName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "methodName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getAccountApplications

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getAccountInvites

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanAccounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanApplications

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanFavoriteAttributes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanGlobalMapStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanInvitations

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanInvites

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanMembers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanMembersRating

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanRatings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClansInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getGMFronts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getProvinces

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getRecommendedClans

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getStrongholdEventClanInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getStrongholdEventSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getStrongholdInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__searchClans

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers._onClansReceived

- Kind: method
- Signature: (self, clansResponse, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clansResponse", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.ClanRequestHandlers.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.GetFrontsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getProvincesIDs", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.clan.handlers.GetFrontsCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.GetFrontsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.GetFrontsCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.GetFrontsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.GetFrontsCtx.getProvincesIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.GetFrontsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.GetFrontsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.handlers.GetFrontsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.handlers.RequestHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.clan.handlers.WebRequestDataType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 121, 
  "attribute_names": [
    "ACCEPT_APPLICATION", 
    "ACCEPT_INVITE", 
    "ACCOUNT_APPLICATIONS_COUNT", 
    "ACCOUNT_INVITES", 
    "AGATE_GET_INVENTORY_ENTITLEMENTS_V5", 
    "AGATE_INVENTORY_ENTITLEMENTS", 
    "CLANS_INFO", 
    "CLAN_ACCOUNTS", 
    "CLAN_APPLICATIONS", 
    "CLAN_FAVOURITE_ATTRS", 
    "CLAN_GLOBAL_MAP_STATS", 
    "CLAN_GM_FRONTS", 
    "CLAN_INFO", 
    "CLAN_INVITATIONS_COUNT", 
    "CLAN_INVITES", 
    "CLAN_MEMBERS", 
    "CLAN_MEMBERS_RATING", 
    "CLAN_PROVINCES", 
    "CLAN_RATINGS", 
    "CLAN_SUPPLY_CLAIM_QUESTS_REWARDS", 
    "CLAN_SUPPLY_GET_PROGRESSION_PROGRESS", 
    "CLAN_SUPPLY_GET_PROGRESSION_SETTINGS", 
    "CLAN_SUPPLY_GET_QUESTS", 
    "CLAN_SUPPLY_GET_SETTINGS", 
    "CLAN_SUPPLY_POST_QUESTS", 
    "CLAN_SUPPLY_PURCHASE_PROGRESSION_STAGE", 
    "CRAFTMACHINE_MODULES_INFO", 
    "CREATE_APPLICATIONS", 
    "CREATE_INVITES", 
    "DECLINE_APPLICATION", 
    "DECLINE_INVITE", 
    "DECLINE_INVITES", 
    "DELETE_BEST_FRIEND", 
    "EVENT_BOARDS_GET_EVENTS_DATA", 
    "EVENT_BOARDS_GET_HANGAR_FLAG", 
    "EVENT_BOARDS_GET_LEADERBOARD", 
    "EVENT_BOARDS_GET_MY_EVENT_TOP", 
    "EVENT_BOARDS_GET_MY_LEADERBOARD_POSITION", 
    "EVENT_BOARDS_GET_PLAYER_DATA", 
    "EVENT_BOARDS_GET_PLAYER_PROGRESSION", 
    "EVENT_BOARDS_JOIN_EVENT", 
    "EVENT_BOARDS_LEAVE_EVENT", 
    "FRIEND_LIST", 
    "FRIEND_STATE", 
    "GET_ACCOUNT_APPLICATIONS", 
    "GET_RECOMMENDED_CLANS", 
    "GIFT_SYSTEM_POST_GIFT", 
    "GIFT_SYSTEM_STATE", 
    "HOF_USER_EXCLUDE", 
    "HOF_USER_INFO", 
    "HOF_USER_RESTORE", 
    "INGAME_TOURNAMENT_GET_DATA", 
    "LOGIN", 
    "LOGOUT", 
    "MAPBOX_PROGRESSION", 
    "MAPBOX_SURVEY_COMPLETE", 
    "MAPBOX_SURVEY_URL", 
    "PING", 
    "PLATFORM_FETCH_PRODUCT_LIST", 
    "PLATFORM_GET_USER_SUBSCRIPTIONS", 
    "POST_GATHER_FRIEND_NY_RESOURCES", 
    "PROMO_GET_TEASER", 
    "PROMO_GET_UNREAD", 
    "PROMO_SEND_LOG", 
    "PROMO_TEASER_SHOWN", 
    "PUT_BEST_FRIEND", 
    "RANKED_LEAGUE_POSITION", 
    "RANKED_YEAR_POSITION", 
    "SEARCH_CLANS", 
    "SPA_GET_ACCOUNT_ATTRIBUTE", 
    "STRONGHOLD_ASSIGN", 
    "STRONGHOLD_BATTLE_QUEUE", 
    "STRONGHOLD_CHANGE_OPENED", 
    "STRONGHOLD_EVENT_CLAN_INFO", 
    "STRONGHOLD_EVENT_GET_FROZEN_VEHICLES", 
    "STRONGHOLD_EVENT_SETTINGS", 
    "STRONGHOLD_EVENT_UNFREEZE_VEHICLE", 
    "STRONGHOLD_GIVE_LEADERSHIP", 
    "STRONGHOLD_INFO", 
    "STRONGHOLD_JOIN_BATTLE", 
    "STRONGHOLD_KICK", 
    "STRONGHOLD_LEAVE", 
    "STRONGHOLD_LEAVE_MODE", 
    "STRONGHOLD_MATCHMAKING_INFO", 
    "STRONGHOLD_SEND_INVITE", 
    "STRONGHOLD_SET_EQUIPMENT_COMMANDER", 
    "STRONGHOLD_SET_PLAYER_STATE", 
    "STRONGHOLD_SET_RESERVE", 
    "STRONGHOLD_SET_SLOT_VEHICLES_FILTER", 
    "STRONGHOLD_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "STRONGHOLD_SET_VEHICLE", 
    "STRONGHOLD_SLOT_VEHICLE_FILTERS_UPDATE", 
    "STRONGHOLD_STATISTICS", 
    "STRONGHOLD_STOP_PLAYERS_MATCHING", 
    "STRONGHOLD_TAKE_LEADERSHIP", 
    "STRONGHOLD_UNASSIGN", 
    "STRONGHOLD_UNSET_RESERVE", 
    "STRONGHOLD_UPDATE", 
    "TOURNAMENT_ASSIGN", 
    "TOURNAMENT_BATTLE_QUEUE", 
    "TOURNAMENT_CHANGE_OPENED", 
    "TOURNAMENT_GIVE_LEADERSHIP", 
    "TOURNAMENT_JOIN_BATTLE", 
    "TOURNAMENT_KICK", 
    "TOURNAMENT_LEAVE", 
    "TOURNAMENT_LEAVE_MODE", 
    "TOURNAMENT_MATCHMAKING_INFO", 
    "TOURNAMENT_SEND_INVITE", 
    "TOURNAMENT_SET_PLAYER_STATE", 
    "TOURNAMENT_SET_SLOT_VEHICLES_FILTER", 
    "TOURNAMENT_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "TOURNAMENT_SET_VEHICLE", 
    "TOURNAMENT_SLOT_VEHICLE_FILTERS_UPDATE", 
    "TOURNAMENT_STOP_PLAYERS_MATCHING", 
    "TOURNAMENT_TAKE_LEADERSHIP", 
    "TOURNAMENT_UPDATE", 
    "UI_LOGGING_SESSION", 
    "W2GT_DATA", 
    "WOTLDA_GET_LOADOUTS", 
    "WOT_SHOP_BUY_STOREFRONT_PRODUCT", 
    "WOT_SHOP_GET_STOREFRONT_PRODUCTS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.wgcg.clan.handlers.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.wgcg.clan.handlers.AccountClanRatingsCtx — DECLARES_METHOD → gui.wgcg.clan.handlers.AccountClanRatingsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.handlers.AccountClanRatingsCtx — DECLARES_METHOD → gui.wgcg.clan.handlers.AccountClanRatingsCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.handlers.AccountClanRatingsCtx — DECLARES_METHOD → gui.wgcg.clan.handlers.AccountClanRatingsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.handlers.AccountClanRatingsCtx — INHERITS → gui.wgcg.base.contexts.AccountsInfoBaseCtx (Runtime class __bases__)
- gui.wgcg.clan.handlers.ClanRatingsCtx — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRatingsCtx.getClanIDs (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRatingsCtx — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRatingsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRatingsCtx — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRatingsCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRatingsCtx — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRatingsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRatingsCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__acceptApplication (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__acceptInvite (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__accountApplications (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__createApplications (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__createInvites (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__declineApplication (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__declineInvite (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__declineInvites (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__doClanRequest (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__doFail (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__doTotalRequest (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getAccountApplications (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getAccountInvites (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanAccounts (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanApplications (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanFavoriteAttributes (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanGlobalMapStats (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanInfo (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanInvitations (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanInvites (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanMembers (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanMembersRating (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClanRatings (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getClansInfo (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getGMFronts (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getProvinces (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getRecommendedClans (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getStrongholdEventClanInfo (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getStrongholdEventSettings (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__getStrongholdInfo (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._ClanRequestHandlers__searchClans (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers._onClansReceived (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.clan.handlers.ClanRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.clan.handlers.ClanRequestHandlers — INHERITS → gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.clan.handlers.GetFrontsCtx — DECLARES_METHOD → gui.wgcg.clan.handlers.GetFrontsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.handlers.GetFrontsCtx — DECLARES_METHOD → gui.wgcg.clan.handlers.GetFrontsCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.handlers.GetFrontsCtx — DECLARES_METHOD → gui.wgcg.clan.handlers.GetFrontsCtx.getProvincesIDs (Runtime class dictionary)
- gui.wgcg.clan.handlers.GetFrontsCtx — DECLARES_METHOD → gui.wgcg.clan.handlers.GetFrontsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.handlers.GetFrontsCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.handlers.RequestHandlers — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.clan.handlers.WebRequestDataType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.clan.handlers.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.clan.handlers — IMPORTS → gui.clans.items (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:52Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 52 relationships.
