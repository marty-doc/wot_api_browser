# messenger.proto.xmpp.wrappers runtime API

- Module: messenger.proto.xmpp.wrappers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:45Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.wrappers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ANY_ITEM_LITERAL", 
    "ARENA_GUI_TYPE_LABEL", 
    "BanInfo", 
    "CHAT_STATE", 
    "ChatMessage", 
    "ClanInfo", 
    "ClientInfo", 
    "IGR_TYPE", 
    "MucInfo", 
    "ReprInjector", 
    "WGExtsInfo", 
    "XMPPChannelData", 
    "XMPP_BAN_COMPONENT", 
    "_BanInfoItem", 
    "absolute_import", 
    "lmap", 
    "long", 
    "makeBanInfo", 
    "makeClanInfo", 
    "makeClientInfo", 
    "makeMucInfo", 
    "namedtuple", 
    "time_utils"
  ]
}

### messenger.proto.xmpp.wrappers.ANY_ITEM_LITERAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.proto.xmpp.wrappers.ARENA_GUI_TYPE_LABEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "LABELS"
  ], 
  "bases": []
}

### messenger.proto.xmpp.wrappers.BanInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_items", 
    "getFirstActiveItem", 
    "isBanned"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.wrappers.BanInfo.getFirstActiveItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers.BanInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "game", 
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/wrappers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.wrappers.BanInfo.isBanned

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers.BanInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "game", 
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/wrappers.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.wrappers.CHAT_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVE", 
    "COMPOSING", 
    "GONE", 
    "INACTIVE", 
    "PAUSED", 
    "RANGE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.wrappers.ChatMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "accountAffiliation", 
    "accountDBID", 
    "accountName", 
    "accountRole", 
    "body", 
    "isFinalInHistory", 
    "isHistory", 
    "requestID", 
    "sentAt", 
    "state", 
    "uuid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.wrappers.ChatMessage.isHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers.ChatMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/wrappers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.wrappers.ClanInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "abbrev", 
    "clear", 
    "dbID", 
    "isInClan", 
    "role", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.wrappers.ClanInfo.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers.ClanInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.wrappers.ClanInfo.isInClan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers.ClanInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.wrappers.ClanInfo.update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers.ClanInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.wrappers.ClientInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ClientInfo(igrID, igrRoomID, gameHost, arenaLabel)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "arenaLabel", 
    "gameHost", 
    "igrID", 
    "igrRoomID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.proto.xmpp.wrappers.ClientInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers.ClientInfo", 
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

### messenger.proto.xmpp.wrappers.ClientInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ClientInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers.ClientInfo", 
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

### messenger.proto.xmpp.wrappers.ClientInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ClientInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers.ClientInfo", 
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

### messenger.proto.xmpp.wrappers.ClientInfo.arenaLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.ClientInfo"
}

### messenger.proto.xmpp.wrappers.ClientInfo.gameHost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.ClientInfo"
}

### messenger.proto.xmpp.wrappers.ClientInfo.igrID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.ClientInfo"
}

### messenger.proto.xmpp.wrappers.ClientInfo.igrRoomID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.ClientInfo"
}

### messenger.proto.xmpp.wrappers.IGR_TYPE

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

### messenger.proto.xmpp.wrappers.MucInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MucInfo(affiliation, role, statuses)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "affiliation", 
    "role", 
    "statuses"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.proto.xmpp.wrappers.MucInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers.MucInfo", 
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

### messenger.proto.xmpp.wrappers.MucInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MucInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers.MucInfo", 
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

### messenger.proto.xmpp.wrappers.MucInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MucInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers.MucInfo", 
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

### messenger.proto.xmpp.wrappers.MucInfo.affiliation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.MucInfo"
}

### messenger.proto.xmpp.wrappers.MucInfo.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.MucInfo"
}

### messenger.proto.xmpp.wrappers.MucInfo.statuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.MucInfo"
}

### messenger.proto.xmpp.wrappers.ReprInjector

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

### messenger.proto.xmpp.wrappers.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers.ReprInjector", 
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

### messenger.proto.xmpp.wrappers.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers.ReprInjector", 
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

### messenger.proto.xmpp.wrappers.WGExtsInfo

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

### messenger.proto.xmpp.wrappers.WGExtsInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers.WGExtsInfo", 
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

### messenger.proto.xmpp.wrappers.WGExtsInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new WGExtsInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers.WGExtsInfo", 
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

### messenger.proto.xmpp.wrappers.WGExtsInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new WGExtsInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers.WGExtsInfo", 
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

### messenger.proto.xmpp.wrappers.WGExtsInfo.ban

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.WGExtsInfo"
}

### messenger.proto.xmpp.wrappers.WGExtsInfo.clan

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.WGExtsInfo"
}

### messenger.proto.xmpp.wrappers.WGExtsInfo.client

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.WGExtsInfo"
}

### messenger.proto.xmpp.wrappers.WGExtsInfo.dbID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.WGExtsInfo"
}

### messenger.proto.xmpp.wrappers.WGExtsInfo.nickname

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.WGExtsInfo"
}

### messenger.proto.xmpp.wrappers.XMPPChannelData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

XMPPChannelData(name,)

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.proto.xmpp.wrappers.XMPPChannelData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers.XMPPChannelData", 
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

### messenger.proto.xmpp.wrappers.XMPPChannelData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new XMPPChannelData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers.XMPPChannelData", 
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

### messenger.proto.xmpp.wrappers.XMPPChannelData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new XMPPChannelData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers.XMPPChannelData", 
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

### messenger.proto.xmpp.wrappers.XMPPChannelData.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers.XMPPChannelData"
}

### messenger.proto.xmpp.wrappers.XMPP_BAN_COMPONENT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "CLAN", 
    "PREBATTLE", 
    "PRIVATE", 
    "STANDARD", 
    "USER", 
    "_STRING_TO_BITMASK", 
    "fromString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.wrappers.XMPP_BAN_COMPONENT.fromString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers.XMPP_BAN_COMPONENT", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_constants.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.wrappers._BanInfoItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_BanInfoItem(source, setter, expiresAt, reason, components, game)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "components", 
    "expiresAt", 
    "game", 
    "reason", 
    "setter", 
    "source"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.proto.xmpp.wrappers._BanInfoItem._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers._BanInfoItem", 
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

### messenger.proto.xmpp.wrappers._BanInfoItem._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _BanInfoItem object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers._BanInfoItem", 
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

### messenger.proto.xmpp.wrappers._BanInfoItem._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _BanInfoItem object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.wrappers._BanInfoItem", 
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

### messenger.proto.xmpp.wrappers._BanInfoItem.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers._BanInfoItem"
}

### messenger.proto.xmpp.wrappers._BanInfoItem.expiresAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers._BanInfoItem"
}

### messenger.proto.xmpp.wrappers._BanInfoItem.game

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers._BanInfoItem"
}

### messenger.proto.xmpp.wrappers._BanInfoItem.reason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers._BanInfoItem"
}

### messenger.proto.xmpp.wrappers._BanInfoItem.setter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers._BanInfoItem"
}

### messenger.proto.xmpp.wrappers._BanInfoItem.source

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.wrappers._BanInfoItem"
}

### messenger.proto.xmpp.wrappers.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

### messenger.proto.xmpp.wrappers.long

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.wrappers.makeBanInfo

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/wrappers.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.xmpp.wrappers.makeClanInfo

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/wrappers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.xmpp.wrappers.makeClientInfo

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/wrappers.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.xmpp.wrappers.makeMucInfo

- Kind: function
- Signature: (info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/wrappers.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.wrappers.namedtuple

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.wrappers.BanInfo — DECLARES_METHOD → messenger.proto.xmpp.wrappers.BanInfo.getFirstActiveItem (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.BanInfo — DECLARES_METHOD → messenger.proto.xmpp.wrappers.BanInfo.isBanned (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.BanInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.wrappers.CHAT_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.wrappers.ChatMessage — DECLARES_METHOD → messenger.proto.xmpp.wrappers.ChatMessage.isHistory (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.ChatMessage — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.wrappers.ClanInfo — DECLARES_METHOD → messenger.proto.xmpp.wrappers.ClanInfo.clear (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.ClanInfo — DECLARES_METHOD → messenger.proto.xmpp.wrappers.ClanInfo.isInClan (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.ClanInfo — DECLARES_METHOD → messenger.proto.xmpp.wrappers.ClanInfo.update (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.ClanInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.wrappers.ClientInfo — DECLARES_METHOD → messenger.proto.xmpp.wrappers.ClientInfo._asdict (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.ClientInfo — DECLARES_METHOD → messenger.proto.xmpp.wrappers.ClientInfo._make (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.ClientInfo — DECLARES_METHOD → messenger.proto.xmpp.wrappers.ClientInfo._replace (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.ClientInfo — DECLARES_PROPERTY → messenger.proto.xmpp.wrappers.ClientInfo.arenaLabel (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.ClientInfo — DECLARES_PROPERTY → messenger.proto.xmpp.wrappers.ClientInfo.gameHost (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.ClientInfo — DECLARES_PROPERTY → messenger.proto.xmpp.wrappers.ClientInfo.igrID (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.ClientInfo — DECLARES_PROPERTY → messenger.proto.xmpp.wrappers.ClientInfo.igrRoomID (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.ClientInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.proto.xmpp.wrappers.MucInfo — DECLARES_METHOD → messenger.proto.xmpp.wrappers.MucInfo._asdict (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.MucInfo — DECLARES_METHOD → messenger.proto.xmpp.wrappers.MucInfo._make (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.MucInfo — DECLARES_METHOD → messenger.proto.xmpp.wrappers.MucInfo._replace (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.MucInfo — DECLARES_PROPERTY → messenger.proto.xmpp.wrappers.MucInfo.affiliation (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.MucInfo — DECLARES_PROPERTY → messenger.proto.xmpp.wrappers.MucInfo.role (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.MucInfo — DECLARES_PROPERTY → messenger.proto.xmpp.wrappers.MucInfo.statuses (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.MucInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.proto.xmpp.wrappers.ReprInjector — DECLARES_METHOD → messenger.proto.xmpp.wrappers.ReprInjector.simple (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.ReprInjector — DECLARES_METHOD → messenger.proto.xmpp.wrappers.ReprInjector.withParent (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.wrappers.WGExtsInfo — DECLARES_METHOD → messenger.proto.xmpp.wrappers.WGExtsInfo._asdict (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.WGExtsInfo — DECLARES_METHOD → messenger.proto.xmpp.wrappers.WGExtsInfo._make (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.WGExtsInfo — DECLARES_METHOD → messenger.proto.xmpp.wrappers.WGExtsInfo._replace (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.WGExtsInfo — DECLARES_PROPERTY → messenger.proto.xmpp.wrappers.WGExtsInfo.ban (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.WGExtsInfo — DECLARES_PROPERTY → messenger.proto.xmpp.wrappers.WGExtsInfo.clan (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.WGExtsInfo — DECLARES_PROPERTY → messenger.proto.xmpp.wrappers.WGExtsInfo.client (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.WGExtsInfo — DECLARES_PROPERTY → messenger.proto.xmpp.wrappers.WGExtsInfo.dbID (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.WGExtsInfo — DECLARES_PROPERTY → messenger.proto.xmpp.wrappers.WGExtsInfo.nickname (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.WGExtsInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.proto.xmpp.wrappers.XMPPChannelData — DECLARES_METHOD → messenger.proto.xmpp.wrappers.XMPPChannelData._asdict (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.XMPPChannelData — DECLARES_METHOD → messenger.proto.xmpp.wrappers.XMPPChannelData._make (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.XMPPChannelData — DECLARES_METHOD → messenger.proto.xmpp.wrappers.XMPPChannelData._replace (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.XMPPChannelData — DECLARES_PROPERTY → messenger.proto.xmpp.wrappers.XMPPChannelData.name (Runtime property descriptor)
- messenger.proto.xmpp.wrappers.XMPPChannelData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.proto.xmpp.wrappers.XMPP_BAN_COMPONENT — DECLARES_METHOD → messenger.proto.xmpp.wrappers.XMPP_BAN_COMPONENT.fromString (Runtime class dictionary)
- messenger.proto.xmpp.wrappers.XMPP_BAN_COMPONENT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.wrappers._BanInfoItem — DECLARES_METHOD → messenger.proto.xmpp.wrappers._BanInfoItem._asdict (Runtime class dictionary)
- messenger.proto.xmpp.wrappers._BanInfoItem — DECLARES_METHOD → messenger.proto.xmpp.wrappers._BanInfoItem._make (Runtime class dictionary)
- messenger.proto.xmpp.wrappers._BanInfoItem — DECLARES_METHOD → messenger.proto.xmpp.wrappers._BanInfoItem._replace (Runtime class dictionary)
- messenger.proto.xmpp.wrappers._BanInfoItem — DECLARES_PROPERTY → messenger.proto.xmpp.wrappers._BanInfoItem.components (Runtime property descriptor)
- messenger.proto.xmpp.wrappers._BanInfoItem — DECLARES_PROPERTY → messenger.proto.xmpp.wrappers._BanInfoItem.expiresAt (Runtime property descriptor)
- messenger.proto.xmpp.wrappers._BanInfoItem — DECLARES_PROPERTY → messenger.proto.xmpp.wrappers._BanInfoItem.game (Runtime property descriptor)
- messenger.proto.xmpp.wrappers._BanInfoItem — DECLARES_PROPERTY → messenger.proto.xmpp.wrappers._BanInfoItem.reason (Runtime property descriptor)
- messenger.proto.xmpp.wrappers._BanInfoItem — DECLARES_PROPERTY → messenger.proto.xmpp.wrappers._BanInfoItem.setter (Runtime property descriptor)
- messenger.proto.xmpp.wrappers._BanInfoItem — DECLARES_PROPERTY → messenger.proto.xmpp.wrappers._BanInfoItem.source (Runtime property descriptor)
- messenger.proto.xmpp.wrappers._BanInfoItem — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.proto.xmpp.wrappers.long — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.wrappers — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:45Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 56 relationships.
