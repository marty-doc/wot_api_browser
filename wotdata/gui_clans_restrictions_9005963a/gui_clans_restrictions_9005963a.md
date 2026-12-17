# gui.clans.restrictions runtime API

- Module: gui.clans.restrictions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:46Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### gui.clans.restrictions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AccountClanLimits", 
    "BaseAccountClanLimits", 
    "CLAN_MEMBER_FLAGS", 
    "ClanMemberPermissions", 
    "DefaultAccountClanLimits", 
    "DefaultClanMemberPermissions", 
    "IItemsCache", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "MAY_SEE_TREASURY", 
    "_CCR", 
    "dependency", 
    "error", 
    "isClanEnabled", 
    "isOutOfWallet", 
    "isValidPattern", 
    "success", 
    "weakref"
  ]
}

### gui.clans.restrictions.AccountClanLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_AccountClanLimits__checkPermissions", 
    "canAcceptApplication", 
    "canAcceptInvite", 
    "canDeclineApplication", 
    "canDeclineInvite", 
    "canHandleClanInvites", 
    "canRevokeApplication", 
    "canRevokeInvite", 
    "canSearchClans", 
    "canSeeTreasury", 
    "canSendApplication", 
    "canSendInvite"
  ], 
  "bases": [
    "gui.clans.restrictions.BaseAccountClanLimits"
  ]
}

### gui.clans.restrictions.AccountClanLimits._AccountClanLimits__checkPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.AccountClanLimits", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "permName", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.AccountClanLimits.canAcceptApplication

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.AccountClanLimits.canAcceptInvite

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.AccountClanLimits.canDeclineApplication

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.AccountClanLimits.canDeclineInvite

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.AccountClanLimits.canHandleClanInvites

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.AccountClanLimits.canRevokeApplication

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.AccountClanLimits.canRevokeInvite

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.AccountClanLimits.canSearchClans

- Kind: method
- Signature: (self, pattern)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pattern"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.AccountClanLimits.canSeeTreasury

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.AccountClanLimits.canSendApplication

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.AccountClanLimits.canSendInvite

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.AccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.BaseAccountClanLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "canAcceptApplication", 
    "canAcceptInvite", 
    "canDeclineApplication", 
    "canDeclineInvite", 
    "canHandleClanInvites", 
    "canRevokeApplication", 
    "canRevokeInvite", 
    "canSearchClans", 
    "canSeeTreasury", 
    "canSendApplication", 
    "canSendInvite"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.restrictions.BaseAccountClanLimits.canAcceptApplication

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.BaseAccountClanLimits.canAcceptInvite

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.BaseAccountClanLimits.canDeclineApplication

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.BaseAccountClanLimits.canDeclineInvite

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.BaseAccountClanLimits.canHandleClanInvites

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.BaseAccountClanLimits.canRevokeApplication

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.BaseAccountClanLimits.canRevokeInvite

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.BaseAccountClanLimits.canSearchClans

- Kind: method
- Signature: (self, pattern)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pattern"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.BaseAccountClanLimits.canSeeTreasury

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.BaseAccountClanLimits.canSendApplication

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.BaseAccountClanLimits.canSendInvite

- Kind: method
- Signature: (self, clan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.BaseAccountClanLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clan"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.CLAN_MEMBER_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "COMMANDER", 
    "DIPLOMAT", 
    "JUNIOR", 
    "LEADER", 
    "MAY_ACTIVATE_ORDER", 
    "MAY_CHANGE_COMMANDER", 
    "MAY_CHANGE_ROLE", 
    "MAY_CHANGE_SETTINGS", 
    "MAY_EDIT_RECRUIT_PROFILE", 
    "MAY_EXCHANGE_MONEY", 
    "MAY_HANDLE_INVITES", 
    "MAY_INVITE", 
    "MAY_REMOVE_CLAN", 
    "MAY_REMOVE_MEMBERS", 
    "PRIVATE", 
    "RECRUIT", 
    "RECRUITER", 
    "RESERVIST", 
    "STAFF", 
    "TREASURER", 
    "VICE_LEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.restrictions.ClanMemberPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_ClanMemberPermissions__checkFlags", 
    "canAcceptInvite", 
    "canActivateReserves", 
    "canChangeCommander", 
    "canChangeRole", 
    "canChangeSettings", 
    "canDeclineInvite", 
    "canEditRecruiterProfile", 
    "canExchangeMoney", 
    "canHandleClanInvites", 
    "canRemoveClan", 
    "canRemoveMembers", 
    "canRevokeApplication", 
    "canSeeClans", 
    "canSendApplication", 
    "canTrade", 
    "isValidAccountType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.restrictions.ClanMemberPermissions._ClanMemberPermissions__checkFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.ClanMemberPermissions.canAcceptInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.ClanMemberPermissions.canActivateReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.ClanMemberPermissions.canChangeCommander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.ClanMemberPermissions.canChangeRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.ClanMemberPermissions.canChangeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.ClanMemberPermissions.canDeclineInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.ClanMemberPermissions.canEditRecruiterProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.ClanMemberPermissions.canExchangeMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.ClanMemberPermissions.canHandleClanInvites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.ClanMemberPermissions.canRemoveClan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.ClanMemberPermissions.canRemoveMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.ClanMemberPermissions.canRevokeApplication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.ClanMemberPermissions.canSeeClans

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.ClanMemberPermissions.canSendApplication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.ClanMemberPermissions.canTrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/restrictions.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.ClanMemberPermissions.isValidAccountType

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.ClanMemberPermissions", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.restrictions.DefaultAccountClanLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.clans.restrictions.BaseAccountClanLimits"
  ]
}

### gui.clans.restrictions.DefaultClanMemberPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.clans.restrictions.ClanMemberPermissions"
  ]
}

### gui.clans.restrictions.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.clans.restrictions.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.restrictions.IItemsCache"
}

### gui.clans.restrictions.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.restrictions.IItemsCache"
}

### gui.clans.restrictions.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.restrictions.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.restrictions.IItemsCache"
}

### gui.clans.restrictions.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.restrictions.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.restrictions.MAY_SEE_TREASURY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.clans.restrictions._CCR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ALREADY_IN_CLAN", 
    "CANT_HANDLE_INVITES", 
    "CANT_SEE_TREASURY", 
    "CANT_SEND_INVITES", 
    "CLAN_APPLICATION_ALREADY_SENT", 
    "CLAN_CONSCRIPTION_CLOSED", 
    "CLAN_ENTER_COOLDOWN", 
    "CLAN_INVITE_ALREADY_RECEIVED", 
    "CLAN_IS_FULL", 
    "CLAN_SEND_INVITES_LIMIT_REACHED", 
    "DEFAULT", 
    "FORBIDDEN_ACCOUNT_TYPE", 
    "NO_RESTRICTIONS", 
    "OWN_CLAN", 
    "RESYNCHRONIZE", 
    "SEARCH_PATTERN_INVALID", 
    "SENT_INVITES_LIMIT_REACHED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.clans.restrictions.error

- Kind: function
- Signature: (reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "reason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/settings.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.isClanEnabled

- Kind: function
- Signature: (attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "attrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/__init__.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.isOutOfWallet

- Kind: function
- Signature: (attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "attrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/__init__.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.isValidPattern

- Kind: function
- Signature: (pattern)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pattern"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/settings.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.restrictions.success

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/settings.py", 
    "first_line": 130, 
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

- gui.clans.restrictions.AccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.AccountClanLimits._AccountClanLimits__checkPermissions (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.AccountClanLimits.canAcceptApplication (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.AccountClanLimits.canAcceptInvite (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.AccountClanLimits.canDeclineApplication (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.AccountClanLimits.canDeclineInvite (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.AccountClanLimits.canHandleClanInvites (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.AccountClanLimits.canRevokeApplication (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.AccountClanLimits.canRevokeInvite (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.AccountClanLimits.canSearchClans (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.AccountClanLimits.canSeeTreasury (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.AccountClanLimits.canSendApplication (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.AccountClanLimits.canSendInvite (Runtime class dictionary)
- gui.clans.restrictions.AccountClanLimits — INHERITS → gui.clans.restrictions.BaseAccountClanLimits (Runtime class __bases__)
- gui.clans.restrictions.BaseAccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.BaseAccountClanLimits.canAcceptApplication (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.BaseAccountClanLimits.canAcceptInvite (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.BaseAccountClanLimits.canDeclineApplication (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.BaseAccountClanLimits.canDeclineInvite (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.BaseAccountClanLimits.canHandleClanInvites (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.BaseAccountClanLimits.canRevokeApplication (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.BaseAccountClanLimits.canRevokeInvite (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.BaseAccountClanLimits.canSearchClans (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.BaseAccountClanLimits.canSeeTreasury (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.BaseAccountClanLimits.canSendApplication (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits — DECLARES_METHOD → gui.clans.restrictions.BaseAccountClanLimits.canSendInvite (Runtime class dictionary)
- gui.clans.restrictions.BaseAccountClanLimits — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.restrictions.CLAN_MEMBER_FLAGS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.restrictions.ClanMemberPermissions — DECLARES_METHOD → gui.clans.restrictions.ClanMemberPermissions._ClanMemberPermissions__checkFlags (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions — DECLARES_METHOD → gui.clans.restrictions.ClanMemberPermissions.canAcceptInvite (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions — DECLARES_METHOD → gui.clans.restrictions.ClanMemberPermissions.canActivateReserves (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions — DECLARES_METHOD → gui.clans.restrictions.ClanMemberPermissions.canChangeCommander (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions — DECLARES_METHOD → gui.clans.restrictions.ClanMemberPermissions.canChangeRole (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions — DECLARES_METHOD → gui.clans.restrictions.ClanMemberPermissions.canChangeSettings (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions — DECLARES_METHOD → gui.clans.restrictions.ClanMemberPermissions.canDeclineInvite (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions — DECLARES_METHOD → gui.clans.restrictions.ClanMemberPermissions.canEditRecruiterProfile (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions — DECLARES_METHOD → gui.clans.restrictions.ClanMemberPermissions.canExchangeMoney (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions — DECLARES_METHOD → gui.clans.restrictions.ClanMemberPermissions.canHandleClanInvites (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions — DECLARES_METHOD → gui.clans.restrictions.ClanMemberPermissions.canRemoveClan (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions — DECLARES_METHOD → gui.clans.restrictions.ClanMemberPermissions.canRemoveMembers (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions — DECLARES_METHOD → gui.clans.restrictions.ClanMemberPermissions.canRevokeApplication (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions — DECLARES_METHOD → gui.clans.restrictions.ClanMemberPermissions.canSeeClans (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions — DECLARES_METHOD → gui.clans.restrictions.ClanMemberPermissions.canSendApplication (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions — DECLARES_METHOD → gui.clans.restrictions.ClanMemberPermissions.canTrade (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions — DECLARES_METHOD → gui.clans.restrictions.ClanMemberPermissions.isValidAccountType (Runtime class dictionary)
- gui.clans.restrictions.ClanMemberPermissions — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.restrictions.DefaultAccountClanLimits — INHERITS → gui.clans.restrictions.BaseAccountClanLimits (Runtime class __bases__)
- gui.clans.restrictions.DefaultClanMemberPermissions — INHERITS → gui.clans.restrictions.ClanMemberPermissions (Runtime class __bases__)
- gui.clans.restrictions.IItemsCache — DECLARES_METHOD → gui.clans.restrictions.IItemsCache.fini (Runtime class dictionary)
- gui.clans.restrictions.IItemsCache — DECLARES_METHOD → gui.clans.restrictions.IItemsCache.init (Runtime class dictionary)
- gui.clans.restrictions.IItemsCache — DECLARES_METHOD → gui.clans.restrictions.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.clans.restrictions.IItemsCache — DECLARES_METHOD → gui.clans.restrictions.IItemsCache.update (Runtime class dictionary)
- gui.clans.restrictions.IItemsCache — DECLARES_PROPERTY → gui.clans.restrictions.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.clans.restrictions.IItemsCache — DECLARES_PROPERTY → gui.clans.restrictions.IItemsCache.items (Runtime property descriptor)
- gui.clans.restrictions.IItemsCache — DECLARES_PROPERTY → gui.clans.restrictions.IItemsCache.waitForSync (Runtime property descriptor)
- gui.clans.restrictions.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.clans.restrictions._CCR — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.restrictions — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.clans.restrictions — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:46Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 57 relationships.
