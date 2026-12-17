# messenger.proto.xmpp.resources runtime API

- Module: messenger.proto.xmpp.resources
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:43Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.resources

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "IGR_TYPE", 
    "PRESENCE", 
    "PRESENCES_ORDER", 
    "PrioritySortKey", 
    "ReprInjector", 
    "Resource", 
    "ResourceDictionary", 
    "SortKey", 
    "USER_TAG", 
    "WGExtsInfo", 
    "WG_GAMES", 
    "absolute_import", 
    "cmp", 
    "g_settings"
  ]
}

### messenger.proto.xmpp.resources.IGR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BASE", 
    "NONE", 
    "PREMIUM", 
    "RANGE"
  ], 
  "bases": []
}

### messenger.proto.xmpp.resources.PRESENCE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AVAILABLE", 
    "AWAY", 
    "CHAT", 
    "DND", 
    "OFFLINE", 
    "RANGE", 
    "UNAVAILABLE", 
    "UNKNOWN", 
    "XA"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.resources.PrioritySortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_cmp", 
    "resItem"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

### messenger.proto.xmpp.resources.PrioritySortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.PrioritySortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.ReprInjector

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

### messenger.proto.xmpp.resources.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.ReprInjector", 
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

### messenger.proto.xmpp.resources.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.ReprInjector", 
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

### messenger.proto.xmpp.resources.Resource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_Resource__mucInfo", 
    "_Resource__order", 
    "_Resource__wgExts", 
    "getBanInfo", 
    "getClanInfo", 
    "getClientInfo", 
    "getMucInfo", 
    "getOrder", 
    "getTags", 
    "getWgDatabaseID", 
    "getWgNickname", 
    "message", 
    "presence", 
    "priority", 
    "replace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.resources.Resource.getBanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.Resource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.Resource.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.Resource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.Resource.getClientInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.Resource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.Resource.getMucInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.Resource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.Resource.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.Resource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.Resource.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.Resource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.Resource.getWgDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.Resource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.Resource.getWgNickname

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.Resource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.Resource.replace

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.Resource", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.ResourceDictionary

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ResourceDictionary__highest", 
    "_ResourceDictionary__initHighestData", 
    "_ResourceDictionary__resources", 
    "clear", 
    "getHighestPriority", 
    "getHighestPriorityID", 
    "getTags", 
    "isEmpty", 
    "removeResource", 
    "setResource"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.resources.ResourceDictionary._ResourceDictionary__initHighestData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.ResourceDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.ResourceDictionary.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.ResourceDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.ResourceDictionary.getHighestPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.ResourceDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.ResourceDictionary.getHighestPriorityID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.ResourceDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.ResourceDictionary.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.ResourceDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.ResourceDictionary.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.ResourceDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.ResourceDictionary.removeResource

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.ResourceDictionary", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.ResourceDictionary.setResource

- Kind: method
- Signature: (self, jid, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.ResourceDictionary", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.SortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_cmp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.resources.SortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.SortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/sort_key.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.USER_TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.resources.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.resources.WGExtsInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

WGExtsInfo(dbID, nickname, client, clan, ban)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ban", 
    "clan", 
    "client", 
    "dbID", 
    "nickname"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.proto.xmpp.resources.WGExtsInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.WGExtsInfo", 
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

### messenger.proto.xmpp.resources.WGExtsInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new WGExtsInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.WGExtsInfo", 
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

### messenger.proto.xmpp.resources.WGExtsInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new WGExtsInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.resources.WGExtsInfo", 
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

### messenger.proto.xmpp.resources.WGExtsInfo.ban

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.resources.WGExtsInfo"
}

### messenger.proto.xmpp.resources.WGExtsInfo.clan

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.resources.WGExtsInfo"
}

### messenger.proto.xmpp.resources.WGExtsInfo.client

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.resources.WGExtsInfo"
}

### messenger.proto.xmpp.resources.WGExtsInfo.dbID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.resources.WGExtsInfo"
}

### messenger.proto.xmpp.resources.WGExtsInfo.nickname

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.resources.WGExtsInfo"
}

### messenger.proto.xmpp.resources.WG_GAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "BLITZ", 
    "GENERALS", 
    "MOB", 
    "TANKS", 
    "WARPLANES", 
    "WARSHIPS", 
    "WEB"
  ], 
  "bases": []
}

### messenger.proto.xmpp.resources.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "cmp(x, y) -> integer\n\nReturn negative if x<y, zero if x==y, positive if x>y.", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.resources.PRESENCE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.resources.PrioritySortKey — DECLARES_METHOD → messenger.proto.xmpp.resources.PrioritySortKey._cmp (Runtime class dictionary)
- messenger.proto.xmpp.resources.PrioritySortKey — INHERITS → gui.shared.sort_key.SortKey (Runtime class __bases__)
- messenger.proto.xmpp.resources.ReprInjector — DECLARES_METHOD → messenger.proto.xmpp.resources.ReprInjector.simple (Runtime class dictionary)
- messenger.proto.xmpp.resources.ReprInjector — DECLARES_METHOD → messenger.proto.xmpp.resources.ReprInjector.withParent (Runtime class dictionary)
- messenger.proto.xmpp.resources.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.resources.ResourceDictionary — DECLARES_METHOD → messenger.proto.xmpp.resources.ResourceDictionary._ResourceDictionary__initHighestData (Runtime class dictionary)
- messenger.proto.xmpp.resources.ResourceDictionary — DECLARES_METHOD → messenger.proto.xmpp.resources.ResourceDictionary.clear (Runtime class dictionary)
- messenger.proto.xmpp.resources.ResourceDictionary — DECLARES_METHOD → messenger.proto.xmpp.resources.ResourceDictionary.getHighestPriority (Runtime class dictionary)
- messenger.proto.xmpp.resources.ResourceDictionary — DECLARES_METHOD → messenger.proto.xmpp.resources.ResourceDictionary.getHighestPriorityID (Runtime class dictionary)
- messenger.proto.xmpp.resources.ResourceDictionary — DECLARES_METHOD → messenger.proto.xmpp.resources.ResourceDictionary.getTags (Runtime class dictionary)
- messenger.proto.xmpp.resources.ResourceDictionary — DECLARES_METHOD → messenger.proto.xmpp.resources.ResourceDictionary.isEmpty (Runtime class dictionary)
- messenger.proto.xmpp.resources.ResourceDictionary — DECLARES_METHOD → messenger.proto.xmpp.resources.ResourceDictionary.removeResource (Runtime class dictionary)
- messenger.proto.xmpp.resources.ResourceDictionary — DECLARES_METHOD → messenger.proto.xmpp.resources.ResourceDictionary.setResource (Runtime class dictionary)
- messenger.proto.xmpp.resources.ResourceDictionary — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.resources.Resource — DECLARES_METHOD → messenger.proto.xmpp.resources.Resource.getBanInfo (Runtime class dictionary)
- messenger.proto.xmpp.resources.Resource — DECLARES_METHOD → messenger.proto.xmpp.resources.Resource.getClanInfo (Runtime class dictionary)
- messenger.proto.xmpp.resources.Resource — DECLARES_METHOD → messenger.proto.xmpp.resources.Resource.getClientInfo (Runtime class dictionary)
- messenger.proto.xmpp.resources.Resource — DECLARES_METHOD → messenger.proto.xmpp.resources.Resource.getMucInfo (Runtime class dictionary)
- messenger.proto.xmpp.resources.Resource — DECLARES_METHOD → messenger.proto.xmpp.resources.Resource.getOrder (Runtime class dictionary)
- messenger.proto.xmpp.resources.Resource — DECLARES_METHOD → messenger.proto.xmpp.resources.Resource.getTags (Runtime class dictionary)
- messenger.proto.xmpp.resources.Resource — DECLARES_METHOD → messenger.proto.xmpp.resources.Resource.getWgDatabaseID (Runtime class dictionary)
- messenger.proto.xmpp.resources.Resource — DECLARES_METHOD → messenger.proto.xmpp.resources.Resource.getWgNickname (Runtime class dictionary)
- messenger.proto.xmpp.resources.Resource — DECLARES_METHOD → messenger.proto.xmpp.resources.Resource.replace (Runtime class dictionary)
- messenger.proto.xmpp.resources.Resource — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.resources.SortKey — DECLARES_METHOD → messenger.proto.xmpp.resources.SortKey._cmp (Runtime class dictionary)
- messenger.proto.xmpp.resources.SortKey — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.resources.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.resources.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.resources.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.resources.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.resources.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.resources.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.xmpp.resources.USER_TAG — DECLARES_METHOD → messenger.proto.xmpp.resources.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.xmpp.resources.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.resources.WGExtsInfo — DECLARES_METHOD → messenger.proto.xmpp.resources.WGExtsInfo._asdict (Runtime class dictionary)
- messenger.proto.xmpp.resources.WGExtsInfo — DECLARES_METHOD → messenger.proto.xmpp.resources.WGExtsInfo._make (Runtime class dictionary)
- messenger.proto.xmpp.resources.WGExtsInfo — DECLARES_METHOD → messenger.proto.xmpp.resources.WGExtsInfo._replace (Runtime class dictionary)
- messenger.proto.xmpp.resources.WGExtsInfo — DECLARES_PROPERTY → messenger.proto.xmpp.resources.WGExtsInfo.ban (Runtime property descriptor)
- messenger.proto.xmpp.resources.WGExtsInfo — DECLARES_PROPERTY → messenger.proto.xmpp.resources.WGExtsInfo.clan (Runtime property descriptor)
- messenger.proto.xmpp.resources.WGExtsInfo — DECLARES_PROPERTY → messenger.proto.xmpp.resources.WGExtsInfo.client (Runtime property descriptor)
- messenger.proto.xmpp.resources.WGExtsInfo — DECLARES_PROPERTY → messenger.proto.xmpp.resources.WGExtsInfo.dbID (Runtime property descriptor)
- messenger.proto.xmpp.resources.WGExtsInfo — DECLARES_PROPERTY → messenger.proto.xmpp.resources.WGExtsInfo.nickname (Runtime property descriptor)
- messenger.proto.xmpp.resources.WGExtsInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:43Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 41 relationships.
