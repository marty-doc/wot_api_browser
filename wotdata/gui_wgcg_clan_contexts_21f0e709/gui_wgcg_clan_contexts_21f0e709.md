# gui.wgcg.clan.contexts runtime API

- Module: gui.wgcg.clan.contexts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:51Z
- Symbols: 192
- Resources: 0

## Runtime symbols

### gui.wgcg.clan.contexts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "ACCEPT_INVITES_COOLDOWN", 
    "AcceptApplicationCtx", 
    "AcceptInviteCtx", 
    "AccountApplicationsCountCtx", 
    "AccountApplicationsCtx", 
    "AccountClanRatingsCtx", 
    "AccountInvitesCtx", 
    "AccountsInfoBaseCtx", 
    "AccountsInfoCtx", 
    "ClanApplicationsCtx", 
    "ClanFavouriteAttributesCtx", 
    "ClanGlobalMapStatsCtx", 
    "ClanInfoCtx", 
    "ClanInvitesCtx", 
    "ClanMembersCtx", 
    "ClanRatingsCtx", 
    "ClanRequestBaseCtx", 
    "ClansInfoCtx", 
    "CommonWebRequestCtx", 
    "CreateInviteCtx", 
    "DECLINE_INVITES_COOLDOWN", 
    "DeclineApplicationCtx", 
    "DeclineInviteCtx", 
    "DeclineInvitesCtx", 
    "GetAccountAppsCount", 
    "GetAccountInvitesCount", 
    "GetClanAppsCount", 
    "GetClanInfoCtx", 
    "GetClanInvitesCount", 
    "GetFrontsCtx", 
    "GetProvincesCtx", 
    "GetRecommendedClansCtx", 
    "PaginatorCtx", 
    "ReprInjector", 
    "SEND_INVITES_COOLDOWN", 
    "SearchClansCtx", 
    "StrongholdEventClanInfoCtx", 
    "StrongholdEventSettingsCtx", 
    "TotalInfoCtx", 
    "WebRequestDataType", 
    "_BaseSearchClanContext", 
    "items", 
    "makeTupleByDict", 
    "stronghold_event"
  ]
}

### gui.wgcg.clan.contexts.ACCEPT_INVITES_COOLDOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.wgcg.clan.contexts.AcceptApplicationCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getApplicationDbID", 
    "getCooldown", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.clan.contexts.AcceptApplicationCtx.getApplicationDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AcceptApplicationCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AcceptApplicationCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AcceptApplicationCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AcceptApplicationCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AcceptApplicationCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AcceptApplicationCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AcceptApplicationCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AcceptApplicationCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AcceptApplicationCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AcceptApplicationCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AcceptApplicationCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AcceptInviteCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getInviteDbID", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.clan.contexts.AcceptInviteCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AcceptInviteCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AcceptInviteCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AcceptInviteCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AcceptInviteCtx.getInviteDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AcceptInviteCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AcceptInviteCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AcceptInviteCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AcceptInviteCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AcceptInviteCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AccountApplicationsCountCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.TotalInfoCtx"
  ]
}

### gui.wgcg.clan.contexts.AccountApplicationsCountCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AccountApplicationsCountCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AccountApplicationsCountCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AccountApplicationsCountCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AccountApplicationsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getAccountDbID", 
    "getDataObj", 
    "getRequestType", 
    "getStatuses", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.PaginatorCtx"
  ]
}

### gui.wgcg.clan.contexts.AccountApplicationsCtx.getAccountDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AccountApplicationsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AccountApplicationsCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AccountApplicationsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AccountApplicationsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AccountApplicationsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AccountApplicationsCtx.getStatuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AccountApplicationsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AccountApplicationsCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AccountApplicationsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AccountClanRatingsCtx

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

### gui.wgcg.clan.contexts.AccountClanRatingsCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AccountClanRatingsCtx", 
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

### gui.wgcg.clan.contexts.AccountClanRatingsCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AccountClanRatingsCtx", 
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

### gui.wgcg.clan.contexts.AccountClanRatingsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AccountClanRatingsCtx", 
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

### gui.wgcg.clan.contexts.AccountInvitesCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getAccountDbID", 
    "getDataObj", 
    "getRequestType", 
    "getStatuses", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.PaginatorCtx"
  ]
}

### gui.wgcg.clan.contexts.AccountInvitesCtx.getAccountDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AccountInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AccountInvitesCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AccountInvitesCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AccountInvitesCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AccountInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AccountInvitesCtx.getStatuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AccountInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AccountInvitesCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AccountInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AccountsInfoBaseCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getAccountsIDs"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.clan.contexts.AccountsInfoBaseCtx.getAccountsIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AccountsInfoBaseCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AccountsInfoCtx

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

### gui.wgcg.clan.contexts.AccountsInfoCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AccountsInfoCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AccountsInfoCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AccountsInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.AccountsInfoCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.AccountsInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanApplicationsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getClanDbID", 
    "getDataObj", 
    "getRequestType", 
    "getStatuses", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.PaginatorCtx"
  ]
}

### gui.wgcg.clan.contexts.ClanApplicationsCtx.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanApplicationsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanApplicationsCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanApplicationsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanApplicationsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanApplicationsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanApplicationsCtx.getStatuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanApplicationsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanApplicationsCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanApplicationsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getClanID", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx.getClanID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

### gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanInfoCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getFields", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

### gui.wgcg.clan.contexts.ClanInfoCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanInfoCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanInfoCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanInfoCtx.getFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanInfoCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanInfoCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanInfoCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanInvitesCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getClanDbID", 
    "getDataObj", 
    "getRequestType", 
    "getStatuses", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.PaginatorCtx"
  ]
}

### gui.wgcg.clan.contexts.ClanInvitesCtx.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanInvitesCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanInvitesCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanInvitesCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanInvitesCtx.getStatuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanInvitesCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanMembersCtx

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
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

### gui.wgcg.clan.contexts.ClanMembersCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanMembersCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanMembersCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanMembersCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanMembersCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanMembersCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanRatingsCtx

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

### gui.wgcg.clan.contexts.ClanRatingsCtx.getClanIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanRatingsCtx", 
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

### gui.wgcg.clan.contexts.ClanRatingsCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanRatingsCtx", 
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

### gui.wgcg.clan.contexts.ClanRatingsCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanRatingsCtx", 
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

### gui.wgcg.clan.contexts.ClanRatingsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanRatingsCtx", 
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

### gui.wgcg.clan.contexts.ClanRequestBaseCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getClanID", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.clan.contexts.ClanRequestBaseCtx.getClanID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanRequestBaseCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanRequestBaseCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanRequestBaseCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanRequestBaseCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanRequestBaseCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClanRequestBaseCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClanRequestBaseCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClansInfoCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getClanIDs", 
    "getDataObj", 
    "getDefDataObj", 
    "getFields", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.clan.contexts.ClansInfoCtx.getClanIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClansInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClansInfoCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClansInfoCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClansInfoCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClansInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClansInfoCtx.getFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClansInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClansInfoCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClansInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ClansInfoCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ClansInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.CommonWebRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getOwnClanDbID", 
    "getCooldown", 
    "getDataObj", 
    "getDefDataObj", 
    "getFields", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

### gui.wgcg.clan.contexts.CommonWebRequestCtx._getOwnClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.CommonWebRequestCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.CommonWebRequestCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.CommonWebRequestCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.CommonWebRequestCtx.getFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.CommonWebRequestCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.CommonWebRequestCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.CommonWebRequestCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.CreateInviteCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getAccountDbIDs", 
    "getClanDbID", 
    "getComment", 
    "getCooldown", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.clan.contexts.CreateInviteCtx.getAccountDbIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.CreateInviteCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.CreateInviteCtx.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.CreateInviteCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.CreateInviteCtx.getComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.CreateInviteCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.CreateInviteCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.CreateInviteCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.CreateInviteCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.CreateInviteCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.CreateInviteCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.CreateInviteCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.CreateInviteCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.CreateInviteCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.CreateInviteCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.CreateInviteCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.DECLINE_INVITES_COOLDOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.wgcg.clan.contexts.DeclineApplicationCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getApplicationDbID", 
    "getCooldown", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.clan.contexts.DeclineApplicationCtx.getApplicationDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.DeclineApplicationCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.DeclineApplicationCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.DeclineApplicationCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.DeclineApplicationCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.DeclineApplicationCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.DeclineApplicationCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.DeclineApplicationCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.DeclineApplicationCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.DeclineApplicationCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.DeclineApplicationCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.DeclineApplicationCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.DeclineInviteCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getInviteDbID", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.clan.contexts.DeclineInviteCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.DeclineInviteCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.DeclineInviteCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.DeclineInviteCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.DeclineInviteCtx.getInviteDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.DeclineInviteCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.DeclineInviteCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.DeclineInviteCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.DeclineInviteCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.DeclineInviteCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.DeclineInvitesCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getInviteDbIDs", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.clan.contexts.DeclineInvitesCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.DeclineInvitesCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.DeclineInvitesCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.DeclineInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.DeclineInvitesCtx.getInviteDbIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.DeclineInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.DeclineInvitesCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.DeclineInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.DeclineInvitesCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.DeclineInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.GetAccountAppsCount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDataObj", 
    "isAuthorizationRequired", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.AccountApplicationsCtx"
  ]
}

### gui.wgcg.clan.contexts.GetAccountAppsCount.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetAccountAppsCount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.GetAccountAppsCount.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetAccountAppsCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.GetAccountAppsCount.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetAccountAppsCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.GetAccountInvitesCount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDataObj", 
    "isAuthorizationRequired", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.AccountInvitesCtx"
  ]
}

### gui.wgcg.clan.contexts.GetAccountInvitesCount.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetAccountInvitesCount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.GetAccountInvitesCount.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetAccountInvitesCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.GetAccountInvitesCount.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetAccountInvitesCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.GetClanAppsCount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDataObj", 
    "isAuthorizationRequired", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanApplicationsCtx"
  ]
}

### gui.wgcg.clan.contexts.GetClanAppsCount.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetClanAppsCount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.GetClanAppsCount.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetClanAppsCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.GetClanAppsCount.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetClanAppsCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.GetClanInfoCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.AccountsInfoCtx"
  ]
}

### gui.wgcg.clan.contexts.GetClanInfoCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetClanInfoCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.GetClanInfoCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetClanInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.GetClanInfoCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetClanInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.GetClanInvitesCount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDataObj", 
    "isAuthorizationRequired", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanInvitesCtx"
  ]
}

### gui.wgcg.clan.contexts.GetClanInvitesCount.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetClanInvitesCount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.GetClanInvitesCount.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetClanInvitesCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.GetClanInvitesCount.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetClanInvitesCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.GetFrontsCtx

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

### gui.wgcg.clan.contexts.GetFrontsCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetFrontsCtx", 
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

### gui.wgcg.clan.contexts.GetFrontsCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetFrontsCtx", 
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

### gui.wgcg.clan.contexts.GetFrontsCtx.getProvincesIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetFrontsCtx", 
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

### gui.wgcg.clan.contexts.GetFrontsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetFrontsCtx", 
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

### gui.wgcg.clan.contexts.GetProvincesCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

### gui.wgcg.clan.contexts.GetProvincesCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetProvincesCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.GetProvincesCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetProvincesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.GetProvincesCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetProvincesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.GetProvincesCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetProvincesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.GetRecommendedClansCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts._BaseSearchClanContext"
  ]
}

### gui.wgcg.clan.contexts.GetRecommendedClansCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.GetRecommendedClansCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.PaginatorCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getFields", 
    "getLimit", 
    "getOffset", 
    "getTotalCount", 
    "isGetTotalCount"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.clan.contexts.PaginatorCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.PaginatorCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.PaginatorCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.PaginatorCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.PaginatorCtx.getFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.PaginatorCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.PaginatorCtx.getLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.PaginatorCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.PaginatorCtx.getOffset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.PaginatorCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.PaginatorCtx.getTotalCount

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.PaginatorCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.PaginatorCtx.isGetTotalCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.PaginatorCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.clan.contexts.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.SEND_INVITES_COOLDOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.wgcg.clan.contexts.SearchClansCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getRequestType", 
    "getSearchCriteria"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts._BaseSearchClanContext"
  ]
}

### gui.wgcg.clan.contexts.SearchClansCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.SearchClansCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.SearchClansCtx.getSearchCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.SearchClansCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.StrongholdEventSettingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.clan.contexts.StrongholdEventSettingsCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.StrongholdEventSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.StrongholdEventSettingsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.StrongholdEventSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.StrongholdEventSettingsCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.StrongholdEventSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.TotalInfoCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getID"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.clan.contexts.TotalInfoCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.TotalInfoCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.TotalInfoCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.TotalInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.TotalInfoCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts.TotalInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.WebRequestDataType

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

### gui.wgcg.clan.contexts._BaseSearchClanContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.PaginatorCtx"
  ]
}

### gui.wgcg.clan.contexts._BaseSearchClanContext.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts._BaseSearchClanContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts._BaseSearchClanContext.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.clan.contexts._BaseSearchClanContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.clan.contexts.makeTupleByDict

- Kind: function
- Signature: (ntClass, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ntClass", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.wgcg.clan.contexts.AcceptApplicationCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AcceptApplicationCtx.getApplicationDbID (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptApplicationCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AcceptApplicationCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptApplicationCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AcceptApplicationCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptApplicationCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AcceptApplicationCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptApplicationCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AcceptApplicationCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptApplicationCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AcceptApplicationCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptApplicationCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.AcceptInviteCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AcceptInviteCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptInviteCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AcceptInviteCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptInviteCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AcceptInviteCtx.getInviteDbID (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptInviteCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AcceptInviteCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptInviteCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AcceptInviteCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.AcceptInviteCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.AccountApplicationsCountCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AccountApplicationsCountCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountApplicationsCountCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AccountApplicationsCountCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountApplicationsCountCtx — INHERITS → gui.wgcg.base.contexts.TotalInfoCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.AccountApplicationsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AccountApplicationsCtx.getAccountDbID (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountApplicationsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AccountApplicationsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountApplicationsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AccountApplicationsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountApplicationsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AccountApplicationsCtx.getStatuses (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountApplicationsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AccountApplicationsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountApplicationsCtx — INHERITS → gui.wgcg.base.contexts.PaginatorCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.AccountClanRatingsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AccountClanRatingsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountClanRatingsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AccountClanRatingsCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountClanRatingsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AccountClanRatingsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountClanRatingsCtx — INHERITS → gui.wgcg.base.contexts.AccountsInfoBaseCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.AccountInvitesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AccountInvitesCtx.getAccountDbID (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountInvitesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AccountInvitesCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountInvitesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AccountInvitesCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountInvitesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AccountInvitesCtx.getStatuses (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountInvitesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AccountInvitesCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountInvitesCtx — INHERITS → gui.wgcg.base.contexts.PaginatorCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.AccountsInfoBaseCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AccountsInfoBaseCtx.getAccountsIDs (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountsInfoBaseCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.AccountsInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AccountsInfoCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountsInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AccountsInfoCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountsInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.AccountsInfoCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.AccountsInfoCtx — INHERITS → gui.wgcg.base.contexts.AccountsInfoBaseCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.ClanApplicationsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanApplicationsCtx.getClanDbID (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanApplicationsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanApplicationsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanApplicationsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanApplicationsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanApplicationsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanApplicationsCtx.getStatuses (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanApplicationsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanApplicationsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanApplicationsCtx — INHERITS → gui.wgcg.base.contexts.PaginatorCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx.getClanID (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanFavouriteAttributesCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanGlobalMapStatsCtx — INHERITS → gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.ClanInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanInfoCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanInfoCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanInfoCtx.getFields (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanInfoCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanInfoCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanInfoCtx.isCaching (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInfoCtx — INHERITS → gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.ClanInvitesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanInvitesCtx.getClanDbID (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInvitesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanInvitesCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInvitesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanInvitesCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInvitesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanInvitesCtx.getStatuses (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInvitesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanInvitesCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanInvitesCtx — INHERITS → gui.wgcg.base.contexts.PaginatorCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.ClanMembersCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanMembersCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanMembersCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanMembersCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanMembersCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanMembersCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanMembersCtx — INHERITS → gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.ClanRatingsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanRatingsCtx.getClanIDs (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanRatingsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanRatingsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanRatingsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanRatingsCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanRatingsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanRatingsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanRatingsCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.ClanRequestBaseCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanRequestBaseCtx.getClanID (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanRequestBaseCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanRequestBaseCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanRequestBaseCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanRequestBaseCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanRequestBaseCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClanRequestBaseCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClanRequestBaseCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.ClansInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClansInfoCtx.getClanIDs (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClansInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClansInfoCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClansInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClansInfoCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClansInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClansInfoCtx.getFields (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClansInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClansInfoCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClansInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.ClansInfoCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.ClansInfoCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.CommonWebRequestCtx._getOwnClanDbID (Runtime class dictionary)
- gui.wgcg.clan.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.CommonWebRequestCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.clan.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.CommonWebRequestCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.CommonWebRequestCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.CommonWebRequestCtx.getFields (Runtime class dictionary)
- gui.wgcg.clan.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.CommonWebRequestCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.CommonWebRequestCtx.isCaching (Runtime class dictionary)
- gui.wgcg.clan.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.CommonWebRequestCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.CommonWebRequestCtx — INHERITS → gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.CreateInviteCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.CreateInviteCtx.getAccountDbIDs (Runtime class dictionary)
- gui.wgcg.clan.contexts.CreateInviteCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.CreateInviteCtx.getClanDbID (Runtime class dictionary)
- gui.wgcg.clan.contexts.CreateInviteCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.CreateInviteCtx.getComment (Runtime class dictionary)
- gui.wgcg.clan.contexts.CreateInviteCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.CreateInviteCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.clan.contexts.CreateInviteCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.CreateInviteCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.CreateInviteCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.CreateInviteCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.CreateInviteCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.CreateInviteCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.CreateInviteCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.CreateInviteCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.CreateInviteCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.DeclineApplicationCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.DeclineApplicationCtx.getApplicationDbID (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineApplicationCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.DeclineApplicationCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineApplicationCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.DeclineApplicationCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineApplicationCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.DeclineApplicationCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineApplicationCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.DeclineApplicationCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineApplicationCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.DeclineApplicationCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineApplicationCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.DeclineInviteCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.DeclineInviteCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineInviteCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.DeclineInviteCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineInviteCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.DeclineInviteCtx.getInviteDbID (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineInviteCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.DeclineInviteCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineInviteCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.DeclineInviteCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineInviteCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.DeclineInvitesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.DeclineInvitesCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineInvitesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.DeclineInvitesCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineInvitesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.DeclineInvitesCtx.getInviteDbIDs (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineInvitesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.DeclineInvitesCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineInvitesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.DeclineInvitesCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.DeclineInvitesCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.GetAccountAppsCount — DECLARES_METHOD → gui.wgcg.clan.contexts.GetAccountAppsCount.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetAccountAppsCount — DECLARES_METHOD → gui.wgcg.clan.contexts.GetAccountAppsCount.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetAccountAppsCount — DECLARES_METHOD → gui.wgcg.clan.contexts.GetAccountAppsCount.isCaching (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetAccountAppsCount — INHERITS → gui.wgcg.clan.contexts.AccountApplicationsCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.GetAccountInvitesCount — DECLARES_METHOD → gui.wgcg.clan.contexts.GetAccountInvitesCount.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetAccountInvitesCount — DECLARES_METHOD → gui.wgcg.clan.contexts.GetAccountInvitesCount.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetAccountInvitesCount — DECLARES_METHOD → gui.wgcg.clan.contexts.GetAccountInvitesCount.isCaching (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetAccountInvitesCount — INHERITS → gui.wgcg.clan.contexts.AccountInvitesCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.GetClanAppsCount — DECLARES_METHOD → gui.wgcg.clan.contexts.GetClanAppsCount.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetClanAppsCount — DECLARES_METHOD → gui.wgcg.clan.contexts.GetClanAppsCount.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetClanAppsCount — DECLARES_METHOD → gui.wgcg.clan.contexts.GetClanAppsCount.isCaching (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetClanAppsCount — INHERITS → gui.wgcg.clan.contexts.ClanApplicationsCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.GetClanInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.GetClanInfoCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetClanInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.GetClanInfoCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetClanInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.GetClanInfoCtx.isCaching (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetClanInfoCtx — INHERITS → gui.wgcg.clan.contexts.AccountsInfoCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.GetClanInvitesCount — DECLARES_METHOD → gui.wgcg.clan.contexts.GetClanInvitesCount.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetClanInvitesCount — DECLARES_METHOD → gui.wgcg.clan.contexts.GetClanInvitesCount.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetClanInvitesCount — DECLARES_METHOD → gui.wgcg.clan.contexts.GetClanInvitesCount.isCaching (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetClanInvitesCount — INHERITS → gui.wgcg.clan.contexts.ClanInvitesCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.GetFrontsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.GetFrontsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetFrontsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.GetFrontsCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetFrontsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.GetFrontsCtx.getProvincesIDs (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetFrontsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.GetFrontsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetFrontsCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.GetProvincesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.GetProvincesCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetProvincesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.GetProvincesCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetProvincesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.GetProvincesCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetProvincesCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.GetProvincesCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetProvincesCtx — INHERITS → gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.GetRecommendedClansCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.GetRecommendedClansCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.GetRecommendedClansCtx — INHERITS → gui.wgcg.clan.contexts._BaseSearchClanContext (Runtime class __bases__)
- gui.wgcg.clan.contexts.PaginatorCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.PaginatorCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.PaginatorCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.PaginatorCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.PaginatorCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.PaginatorCtx.getFields (Runtime class dictionary)
- gui.wgcg.clan.contexts.PaginatorCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.PaginatorCtx.getLimit (Runtime class dictionary)
- gui.wgcg.clan.contexts.PaginatorCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.PaginatorCtx.getOffset (Runtime class dictionary)
- gui.wgcg.clan.contexts.PaginatorCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.PaginatorCtx.getTotalCount (Runtime class dictionary)
- gui.wgcg.clan.contexts.PaginatorCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.PaginatorCtx.isGetTotalCount (Runtime class dictionary)
- gui.wgcg.clan.contexts.PaginatorCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.ReprInjector — DECLARES_METHOD → gui.wgcg.clan.contexts.ReprInjector.simple (Runtime class dictionary)
- gui.wgcg.clan.contexts.ReprInjector — DECLARES_METHOD → gui.wgcg.clan.contexts.ReprInjector.withParent (Runtime class dictionary)
- gui.wgcg.clan.contexts.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.clan.contexts.SearchClansCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.SearchClansCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.SearchClansCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.SearchClansCtx.getSearchCriteria (Runtime class dictionary)
- gui.wgcg.clan.contexts.SearchClansCtx — INHERITS → gui.wgcg.clan.contexts._BaseSearchClanContext (Runtime class __bases__)
- gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.StrongholdEventClanInfoCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.StrongholdEventSettingsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.StrongholdEventSettingsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.StrongholdEventSettingsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.StrongholdEventSettingsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts.StrongholdEventSettingsCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.StrongholdEventSettingsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.clan.contexts.StrongholdEventSettingsCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.TotalInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.TotalInfoCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.TotalInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.TotalInfoCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts.TotalInfoCtx — DECLARES_METHOD → gui.wgcg.clan.contexts.TotalInfoCtx.getID (Runtime class dictionary)
- gui.wgcg.clan.contexts.TotalInfoCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts.WebRequestDataType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.clan.contexts._BaseSearchClanContext — DECLARES_METHOD → gui.wgcg.clan.contexts._BaseSearchClanContext.getDataObj (Runtime class dictionary)
- gui.wgcg.clan.contexts._BaseSearchClanContext — DECLARES_METHOD → gui.wgcg.clan.contexts._BaseSearchClanContext.getRequestType (Runtime class dictionary)
- gui.wgcg.clan.contexts._BaseSearchClanContext — INHERITS → gui.wgcg.base.contexts.PaginatorCtx (Runtime class __bases__)
- gui.wgcg.clan.contexts — IMPORTS → gui.clans.data_wrapper.stronghold_event (Runtime module namespace reference)
- gui.wgcg.clan.contexts — IMPORTS → gui.clans.items (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:51Z | runtime_introspection | Read-only REPL inventory: 192 symbols and 189 relationships.
