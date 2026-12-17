# gui.clans.clan_account_profile runtime API

- Module: gui.clans.clan_account_profile
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:41Z
- Symbols: 121
- Resources: 0

## Runtime symbols

### gui.clans.clan_account_profile

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "CLAN_INVITE_STATES", 
    "CONST_CONTAINER", 
    "CachedValue", 
    "ClanAccountProfile", 
    "ClanCache", 
    "ClanMemberPermissions", 
    "DefaultClanMemberPermissions", 
    "GetClanInfoCtx", 
    "IClanNotificationController", 
    "IItemsCache", 
    "INVITE_LIMITS_LIFE_TIME", 
    "LOG_DEBUG", 
    "MyClanAccountProfile", 
    "ResponseCodes", 
    "SYNC_KEYS", 
    "WGNC_DATA_PROXY_TYPE", 
    "WebRequestDataType", 
    "_CACHE_KEYS", 
    "_ClanInfo", 
    "adisp_process", 
    "clans_fmts", 
    "defaultdict", 
    "dependency", 
    "getAccountDatabaseID", 
    "isInClanEnterCooldown", 
    "namedtuple", 
    "passCensor", 
    "showClanJoinAward", 
    "weakref"
  ]
}

### gui.clans.clan_account_profile.CLAN_INVITE_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ACCEPTED", 
    "ACTIVE", 
    "ALL", 
    "DECLINED", 
    "DECLINED_RESENT", 
    "DELETED", 
    "ERROR", 
    "EXPIRED", 
    "EXPIRED_RESENT", 
    "PROCESSED", 
    "isActive"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.clans.clan_account_profile.CLAN_INVITE_STATES.isActive

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.CLAN_INVITE_STATES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/settings.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.clan_account_profile.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.CachedValue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_now", 
    "get", 
    "getCachedValue", 
    "isExpired", 
    "set", 
    "sync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.clan_account_profile.CachedValue._now

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.CachedValue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 850, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.CachedValue.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.CachedValue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defValue"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 835, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.CachedValue.getCachedValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.CachedValue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.CachedValue.isExpired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.CachedValue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.CachedValue.set

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.CachedValue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.CachedValue.sync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.CachedValue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 847, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "_ClanAccountProfile__changeInvitesState", 
    "_ClanAccountProfile__changeWebInfo", 
    "_ClanAccountProfile__removeInvites", 
    "_getClanInfoValue", 
    "_notificationCtrl", 
    "_resyncBwInfo", 
    "fini", 
    "getApplicationsCount", 
    "getClanAbbrev", 
    "getClanCooldownTill", 
    "getClanDbID", 
    "getClanDossier", 
    "getClanFullName", 
    "getClanName", 
    "getDbID", 
    "getInvitesCount", 
    "getJoinedAt", 
    "getMyClanPermissions", 
    "getPermissions", 
    "getRole", 
    "getRoleUserString", 
    "hasClanInvite", 
    "isClanApplicationSent", 
    "isInClan", 
    "isInClanEnterCooldown", 
    "isInvitesLimitReached", 
    "isSynced", 
    "processClanCache", 
    "processClanMembersListChange", 
    "processRequestResponse", 
    "processWgncNotification", 
    "resync", 
    "resyncApps", 
    "resyncBwInfo", 
    "resyncInvites", 
    "resyncWebClanInfo", 
    "updateClanCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.clan_account_profile.ClanAccountProfile._ClanAccountProfile__changeInvitesState

- Kind: method
- Signature: (self, invites, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "invites", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile._ClanAccountProfile__changeWebInfo

- Kind: method
- Signature: (self, fieldName, value, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "fieldName", 
      "value", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile._ClanAccountProfile__removeInvites

- Kind: method
- Signature: (self, invites)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invites"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile._getClanInfoValue

- Kind: method
- Signature: (self, index, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile._resyncBwInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "clanBwInfo"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.getApplicationsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.getClanCooldownTill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.getClanDossier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.getClanFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.getClanName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.getDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.getInvitesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.getJoinedAt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.getMyClanPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.getPermissions

- Kind: method
- Signature: (self, clanDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDossier"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.getRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.getRoleUserString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.hasClanInvite

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.isClanApplicationSent

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.isInClan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.isInClanEnterCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.isInvitesLimitReached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.isSynced

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.processClanCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.processClanMembersListChange

- Kind: method
- Signature: (self, memberIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "memberIDs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.processRequestResponse

- Kind: method
- Signature: (self, ctx, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "response"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.processWgncNotification

- Kind: method
- Signature: (self, notifID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notifID", 
      "item"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.resync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.resyncApps

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.resyncBwInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.resyncInvites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.resyncWebClanInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.clan_account_profile.ClanAccountProfile.updateClanCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanAccountProfile", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "KEYS", 
    "_getCache", 
    "_setCache", 
    "clear", 
    "get", 
    "set", 
    "write"
  ], 
  "bases": [
    "helpers.local_cache.FileLocalCache"
  ]
}

### gui.clans.clan_account_profile.ClanCache._getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanCache._setCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanCache.get

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanCache.set

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanCache.write

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ClanMemberPermissions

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

### gui.clans.clan_account_profile.ClanMemberPermissions._ClanMemberPermissions__checkFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions", 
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

### gui.clans.clan_account_profile.ClanMemberPermissions.canAcceptInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions", 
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

### gui.clans.clan_account_profile.ClanMemberPermissions.canActivateReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions", 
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

### gui.clans.clan_account_profile.ClanMemberPermissions.canChangeCommander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions", 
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

### gui.clans.clan_account_profile.ClanMemberPermissions.canChangeRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions", 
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

### gui.clans.clan_account_profile.ClanMemberPermissions.canChangeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions", 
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

### gui.clans.clan_account_profile.ClanMemberPermissions.canDeclineInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions", 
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

### gui.clans.clan_account_profile.ClanMemberPermissions.canEditRecruiterProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions", 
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

### gui.clans.clan_account_profile.ClanMemberPermissions.canExchangeMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions", 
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

### gui.clans.clan_account_profile.ClanMemberPermissions.canHandleClanInvites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions", 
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

### gui.clans.clan_account_profile.ClanMemberPermissions.canRemoveClan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions", 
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

### gui.clans.clan_account_profile.ClanMemberPermissions.canRemoveMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions", 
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

### gui.clans.clan_account_profile.ClanMemberPermissions.canRevokeApplication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions", 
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

### gui.clans.clan_account_profile.ClanMemberPermissions.canSeeClans

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions", 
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

### gui.clans.clan_account_profile.ClanMemberPermissions.canSendApplication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions", 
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

### gui.clans.clan_account_profile.ClanMemberPermissions.canTrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions", 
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

### gui.clans.clan_account_profile.ClanMemberPermissions.isValidAccountType

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.ClanMemberPermissions", 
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

### gui.clans.clan_account_profile.DefaultClanMemberPermissions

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

### gui.clans.clan_account_profile.GetClanInfoCtx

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

### gui.clans.clan_account_profile.GetClanInfoCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.GetClanInfoCtx", 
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

### gui.clans.clan_account_profile.GetClanInfoCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.GetClanInfoCtx", 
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

### gui.clans.clan_account_profile.GetClanInfoCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.GetClanInfoCtx", 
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

### gui.clans.clan_account_profile.IClanNotificationController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getCounters", 
    "resetCounters", 
    "setCounters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.clans.clan_account_profile.IClanNotificationController.getCounters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.IClanNotificationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aliases"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.IClanNotificationController.resetCounters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.IClanNotificationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.IClanNotificationController.setCounters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.IClanNotificationController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "alias", 
      "count", 
      "isIncrement"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.IItemsCache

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

### gui.clans.clan_account_profile.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_account_profile.IItemsCache"
}

### gui.clans.clan_account_profile.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.IItemsCache", 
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

### gui.clans.clan_account_profile.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.IItemsCache", 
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

### gui.clans.clan_account_profile.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_account_profile.IItemsCache"
}

### gui.clans.clan_account_profile.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.IItemsCache", 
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

### gui.clans.clan_account_profile.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.IItemsCache", 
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

### gui.clans.clan_account_profile.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_account_profile.IItemsCache"
}

### gui.clans.clan_account_profile.INVITE_LIMITS_LIFE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.clans.clan_account_profile.LOG_DEBUG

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

### gui.clans.clan_account_profile.MyClanAccountProfile

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "itemsCache", 
    "resyncBwInfo"
  ], 
  "bases": [
    "gui.clans.clan_account_profile.ClanAccountProfile"
  ]
}

### gui.clans.clan_account_profile.MyClanAccountProfile.resyncBwInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile.MyClanAccountProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_account_profile.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.ResponseCodes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "ACCOUNT_ALREADY_APPLIED", 
    "ACCOUNT_ALREADY_INVITED", 
    "ACCOUNT_ALREADY_IN_CLAN", 
    "ACCOUNT_BANNED", 
    "ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "ACCOUNT_IN_COOLDOWN", 
    "ACCOUNT_IN_TRANSACTION", 
    "ACCOUNT_NOT_IN_CLAN", 
    "APPLICATION_DOES_NOT_EXIST", 
    "APPLICATION_IS_NOT_ACTIVE", 
    "AUTHENTIFICATION_ERROR", 
    "BAD_REQUEST", 
    "CLAN_ALREADY_DISBANDED", 
    "CLAN_DOES_NOT_EXIST", 
    "CLAN_IN_TRANSACTION", 
    "CLAN_IS_DISBANDED", 
    "CLAN_IS_FULL", 
    "CLAN_IS_NOT_ACTIVE", 
    "EXPORTER_DISABLED", 
    "EXPORTER_ERROR", 
    "GLOBAL_MAP_DISABLED", 
    "GLOBAL_MAP_ERROR", 
    "INVITE_DOES_NOT_EXIST", 
    "INVITE_IS_NOT_ACTIVE", 
    "NO_ERRORS", 
    "PERMISSION_DENIED", 
    "RATINGS_NOT_FOUND", 
    "RECRUITING_POLICY_MISMATCH", 
    "SPA_DISABLED", 
    "SPA_ERROR", 
    "STRONGHOLD_NOT_FOUND", 
    "TOO_MANY_APPLICATIONS", 
    "TOO_MANY_INVITES", 
    "UNKNOWN_ACCOUNT", 
    "UNKNOWN_ERROR", 
    "W2GT_ERROR", 
    "WGCCBE_DISABLED", 
    "WGCCBE_ERROR", 
    "WGCCFE_DISABLED", 
    "WGCCFE_ERROR", 
    "WGCG_ERROR", 
    "WGRS_DISABLED", 
    "WGRS_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.clan_account_profile.SYNC_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "APPS", 
    "CLAN_INFO", 
    "INVITES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.clans.clan_account_profile.WGNC_DATA_PROXY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BECOME_RECRUITER", 
    "CLAN_APP", 
    "CLAN_APP_ACCEPTED", 
    "CLAN_APP_ACCEPTED_FOR_MEMBERS", 
    "CLAN_APP_DECLINED", 
    "CLAN_APP_DECLINED_FOR_MEMBERS", 
    "CLAN_INVITE", 
    "CLAN_INVITES_CREATED", 
    "CLAN_INVITE_ACCEPTED", 
    "CLAN_INVITE_DECLINED", 
    "CLAN_SUPPLY_QUEST_UPDATE", 
    "INTEGRATED_AUCTION_RATE_BELOW_COMPETITIVE", 
    "INTEGRATED_AUCTION_RATE_ERROR", 
    "INTEGRATED_AUCTION_RATE_LOST", 
    "MAPBOX_EVENT_ENDED_NOTIFICATION", 
    "MAPBOX_EVENT_STARTED_NOTIFICATION", 
    "MAPBOX_REWARD_RECEIVED_NOTIFICATION", 
    "MAPBOX_SURVEY_AVAILABLE_NOTIFICATION", 
    "PAYMENT_METHOD_CHANGE_NOTIFICATION", 
    "SHOW_IN_BROWSER", 
    "SHOW_PROMO_TEASER", 
    "SHOW_REFERRAL_WINDOW", 
    "UNDEFINED", 
    "UPDATE_CLAN_NOTIFICATION", 
    "UPDATE_REFERRAL_BUBBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.clan_account_profile.WebRequestDataType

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

### gui.clans.clan_account_profile._CACHE_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "APPS", 
    "INVITES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.clans.clan_account_profile._ClanInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ClanInfo(clanName, clanAbbrev, chatChannelDBID, memberFlags, enteringTime)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "chatChannelDBID", 
    "clanAbbrev", 
    "clanName", 
    "enteringTime", 
    "memberFlags"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.clans.clan_account_profile._ClanInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile._ClanInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile._ClanInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ClanInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile._ClanInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile._ClanInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ClanInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.clans.clan_account_profile._ClanInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.clans.clan_account_profile._ClanInfo.chatChannelDBID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_account_profile._ClanInfo"
}

### gui.clans.clan_account_profile._ClanInfo.clanAbbrev

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_account_profile._ClanInfo"
}

### gui.clans.clan_account_profile._ClanInfo.clanName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_account_profile._ClanInfo"
}

### gui.clans.clan_account_profile._ClanInfo.enteringTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_account_profile._ClanInfo"
}

### gui.clans.clan_account_profile._ClanInfo.memberFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.clan_account_profile._ClanInfo"
}

### gui.clans.clan_account_profile.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.clans.clan_account_profile.getAccountDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/__init__.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.isInClanEnterCooldown

- Kind: function
- Signature: (clanCooldownTill)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "clanCooldownTill"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.clan_account_profile.passCensor

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/__init__.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.clan_account_profile.showClanJoinAward

- Kind: function
- Signature: (clanAbbrev, clanName, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "clanAbbrev", 
      "clanName", 
      "clanDbID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/awards/event_dispatcher.py", 
    "first_line": 10, 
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

- gui.clans.clan_account_profile.CLAN_INVITE_STATES — DECLARES_METHOD → gui.clans.clan_account_profile.CLAN_INVITE_STATES.isActive (Runtime class dictionary)
- gui.clans.clan_account_profile.CLAN_INVITE_STATES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.clan_account_profile.CONST_CONTAINER — DECLARES_METHOD → gui.clans.clan_account_profile.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.clans.clan_account_profile.CONST_CONTAINER — DECLARES_METHOD → gui.clans.clan_account_profile.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.clans.clan_account_profile.CONST_CONTAINER — DECLARES_METHOD → gui.clans.clan_account_profile.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.clans.clan_account_profile.CONST_CONTAINER — DECLARES_METHOD → gui.clans.clan_account_profile.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.clans.clan_account_profile.CONST_CONTAINER — DECLARES_METHOD → gui.clans.clan_account_profile.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.clans.clan_account_profile.CONST_CONTAINER — DECLARES_METHOD → gui.clans.clan_account_profile.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.clans.clan_account_profile.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.clan_account_profile.CachedValue — DECLARES_METHOD → gui.clans.clan_account_profile.CachedValue._now (Runtime class dictionary)
- gui.clans.clan_account_profile.CachedValue — DECLARES_METHOD → gui.clans.clan_account_profile.CachedValue.get (Runtime class dictionary)
- gui.clans.clan_account_profile.CachedValue — DECLARES_METHOD → gui.clans.clan_account_profile.CachedValue.getCachedValue (Runtime class dictionary)
- gui.clans.clan_account_profile.CachedValue — DECLARES_METHOD → gui.clans.clan_account_profile.CachedValue.isExpired (Runtime class dictionary)
- gui.clans.clan_account_profile.CachedValue — DECLARES_METHOD → gui.clans.clan_account_profile.CachedValue.set (Runtime class dictionary)
- gui.clans.clan_account_profile.CachedValue — DECLARES_METHOD → gui.clans.clan_account_profile.CachedValue.sync (Runtime class dictionary)
- gui.clans.clan_account_profile.CachedValue — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile._ClanAccountProfile__changeInvitesState (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile._ClanAccountProfile__changeWebInfo (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile._ClanAccountProfile__removeInvites (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile._getClanInfoValue (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile._resyncBwInfo (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.fini (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.getApplicationsCount (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.getClanAbbrev (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.getClanCooldownTill (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.getClanDbID (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.getClanDossier (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.getClanFullName (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.getClanName (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.getDbID (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.getInvitesCount (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.getJoinedAt (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.getMyClanPermissions (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.getPermissions (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.getRole (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.getRoleUserString (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.hasClanInvite (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.isClanApplicationSent (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.isInClan (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.isInClanEnterCooldown (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.isInvitesLimitReached (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.isSynced (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.processClanCache (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.processClanMembersListChange (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.processRequestResponse (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.processWgncNotification (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.resync (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.resyncApps (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.resyncBwInfo (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.resyncInvites (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.resyncWebClanInfo (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.ClanAccountProfile.updateClanCache (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanAccountProfile — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.clan_account_profile.ClanCache — DECLARES_METHOD → gui.clans.clan_account_profile.ClanCache._getCache (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanCache — DECLARES_METHOD → gui.clans.clan_account_profile.ClanCache._setCache (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanCache — DECLARES_METHOD → gui.clans.clan_account_profile.ClanCache.clear (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanCache — DECLARES_METHOD → gui.clans.clan_account_profile.ClanCache.get (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanCache — DECLARES_METHOD → gui.clans.clan_account_profile.ClanCache.set (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanCache — DECLARES_METHOD → gui.clans.clan_account_profile.ClanCache.write (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanCache — INHERITS → helpers.local_cache.FileLocalCache (Runtime class __bases__)
- gui.clans.clan_account_profile.ClanMemberPermissions — DECLARES_METHOD → gui.clans.clan_account_profile.ClanMemberPermissions._ClanMemberPermissions__checkFlags (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions — DECLARES_METHOD → gui.clans.clan_account_profile.ClanMemberPermissions.canAcceptInvite (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions — DECLARES_METHOD → gui.clans.clan_account_profile.ClanMemberPermissions.canActivateReserves (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions — DECLARES_METHOD → gui.clans.clan_account_profile.ClanMemberPermissions.canChangeCommander (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions — DECLARES_METHOD → gui.clans.clan_account_profile.ClanMemberPermissions.canChangeRole (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions — DECLARES_METHOD → gui.clans.clan_account_profile.ClanMemberPermissions.canChangeSettings (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions — DECLARES_METHOD → gui.clans.clan_account_profile.ClanMemberPermissions.canDeclineInvite (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions — DECLARES_METHOD → gui.clans.clan_account_profile.ClanMemberPermissions.canEditRecruiterProfile (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions — DECLARES_METHOD → gui.clans.clan_account_profile.ClanMemberPermissions.canExchangeMoney (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions — DECLARES_METHOD → gui.clans.clan_account_profile.ClanMemberPermissions.canHandleClanInvites (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions — DECLARES_METHOD → gui.clans.clan_account_profile.ClanMemberPermissions.canRemoveClan (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions — DECLARES_METHOD → gui.clans.clan_account_profile.ClanMemberPermissions.canRemoveMembers (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions — DECLARES_METHOD → gui.clans.clan_account_profile.ClanMemberPermissions.canRevokeApplication (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions — DECLARES_METHOD → gui.clans.clan_account_profile.ClanMemberPermissions.canSeeClans (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions — DECLARES_METHOD → gui.clans.clan_account_profile.ClanMemberPermissions.canSendApplication (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions — DECLARES_METHOD → gui.clans.clan_account_profile.ClanMemberPermissions.canTrade (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions — DECLARES_METHOD → gui.clans.clan_account_profile.ClanMemberPermissions.isValidAccountType (Runtime class dictionary)
- gui.clans.clan_account_profile.ClanMemberPermissions — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.clan_account_profile.DefaultClanMemberPermissions — INHERITS → gui.clans.restrictions.ClanMemberPermissions (Runtime class __bases__)
- gui.clans.clan_account_profile.GetClanInfoCtx — DECLARES_METHOD → gui.clans.clan_account_profile.GetClanInfoCtx.getDataObj (Runtime class dictionary)
- gui.clans.clan_account_profile.GetClanInfoCtx — DECLARES_METHOD → gui.clans.clan_account_profile.GetClanInfoCtx.getDefDataObj (Runtime class dictionary)
- gui.clans.clan_account_profile.GetClanInfoCtx — DECLARES_METHOD → gui.clans.clan_account_profile.GetClanInfoCtx.isCaching (Runtime class dictionary)
- gui.clans.clan_account_profile.GetClanInfoCtx — INHERITS → gui.wgcg.clan.contexts.AccountsInfoCtx (Runtime class __bases__)
- gui.clans.clan_account_profile.IClanNotificationController — DECLARES_METHOD → gui.clans.clan_account_profile.IClanNotificationController.getCounters (Runtime class dictionary)
- gui.clans.clan_account_profile.IClanNotificationController — DECLARES_METHOD → gui.clans.clan_account_profile.IClanNotificationController.resetCounters (Runtime class dictionary)
- gui.clans.clan_account_profile.IClanNotificationController — DECLARES_METHOD → gui.clans.clan_account_profile.IClanNotificationController.setCounters (Runtime class dictionary)
- gui.clans.clan_account_profile.IClanNotificationController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.clans.clan_account_profile.IItemsCache — DECLARES_METHOD → gui.clans.clan_account_profile.IItemsCache.fini (Runtime class dictionary)
- gui.clans.clan_account_profile.IItemsCache — DECLARES_METHOD → gui.clans.clan_account_profile.IItemsCache.init (Runtime class dictionary)
- gui.clans.clan_account_profile.IItemsCache — DECLARES_METHOD → gui.clans.clan_account_profile.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.clans.clan_account_profile.IItemsCache — DECLARES_METHOD → gui.clans.clan_account_profile.IItemsCache.update (Runtime class dictionary)
- gui.clans.clan_account_profile.IItemsCache — DECLARES_PROPERTY → gui.clans.clan_account_profile.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.clans.clan_account_profile.IItemsCache — DECLARES_PROPERTY → gui.clans.clan_account_profile.IItemsCache.items (Runtime property descriptor)
- gui.clans.clan_account_profile.IItemsCache — DECLARES_PROPERTY → gui.clans.clan_account_profile.IItemsCache.waitForSync (Runtime property descriptor)
- gui.clans.clan_account_profile.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.clans.clan_account_profile.MyClanAccountProfile — DECLARES_METHOD → gui.clans.clan_account_profile.MyClanAccountProfile.resyncBwInfo (Runtime class dictionary)
- gui.clans.clan_account_profile.MyClanAccountProfile — INHERITS → gui.clans.clan_account_profile.ClanAccountProfile (Runtime class __bases__)
- gui.clans.clan_account_profile.ResponseCodes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.clan_account_profile.SYNC_KEYS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.clan_account_profile.WGNC_DATA_PROXY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.clan_account_profile.WebRequestDataType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.clan_account_profile._CACHE_KEYS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.clan_account_profile._ClanInfo — DECLARES_METHOD → gui.clans.clan_account_profile._ClanInfo._asdict (Runtime class dictionary)
- gui.clans.clan_account_profile._ClanInfo — DECLARES_METHOD → gui.clans.clan_account_profile._ClanInfo._make (Runtime class dictionary)
- gui.clans.clan_account_profile._ClanInfo — DECLARES_METHOD → gui.clans.clan_account_profile._ClanInfo._replace (Runtime class dictionary)
- gui.clans.clan_account_profile._ClanInfo — DECLARES_PROPERTY → gui.clans.clan_account_profile._ClanInfo.chatChannelDBID (Runtime property descriptor)
- gui.clans.clan_account_profile._ClanInfo — DECLARES_PROPERTY → gui.clans.clan_account_profile._ClanInfo.clanAbbrev (Runtime property descriptor)
- gui.clans.clan_account_profile._ClanInfo — DECLARES_PROPERTY → gui.clans.clan_account_profile._ClanInfo.clanName (Runtime property descriptor)
- gui.clans.clan_account_profile._ClanInfo — DECLARES_PROPERTY → gui.clans.clan_account_profile._ClanInfo.enteringTime (Runtime property descriptor)
- gui.clans.clan_account_profile._ClanInfo — DECLARES_PROPERTY → gui.clans.clan_account_profile._ClanInfo.memberFlags (Runtime property descriptor)
- gui.clans.clan_account_profile._ClanInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.clans.clan_account_profile.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.clans.clan_account_profile — IMPORTS → gui.clans.formatters (Runtime module namespace reference)
- gui.clans.clan_account_profile — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.clans.clan_account_profile — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:41Z | runtime_introspection | Read-only REPL inventory: 121 symbols and 115 relationships.
