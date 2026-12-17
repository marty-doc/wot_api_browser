# messenger.proto.bw_chat2.wrappers runtime API

- Module: messenger.proto.bw_chat2.wrappers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:47Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### messenger.proto.bw_chat2.wrappers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ArenaDataFactory", 
    "ArenaHistoryIterator", 
    "ArenaMessageVO", 
    "CHAT_TYPE", 
    "ChannelProtoData", 
    "ClanInfo", 
    "IDataFactory", 
    "SearchResultIterator", 
    "SharedUserEntity", 
    "UnitDataFactory", 
    "UnitHistoryIterator", 
    "UnitMessageVO", 
    "_MessageVO", 
    "absolute_import", 
    "long", 
    "makeLocalServerTime", 
    "messageArgs", 
    "namedtuple", 
    "pickle", 
    "transport", 
    "unicode"
  ]
}

### messenger.proto.bw_chat2.wrappers.ArenaDataFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "broadcastArgs", 
    "historyIter", 
    "messageVO"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.wrappers.IDataFactory"
  ]
}

### messenger.proto.bw_chat2.wrappers.ArenaDataFactory.broadcastArgs

- Kind: method
- Signature: (self, text, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.wrappers.ArenaDataFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/wrappers.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.wrappers.ArenaDataFactory.historyIter

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.wrappers.ArenaDataFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/wrappers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.wrappers.ArenaDataFactory.messageVO

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.wrappers.ArenaDataFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/wrappers.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.wrappers.ArenaHistoryIterator

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/wrappers.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.wrappers.ArenaMessageVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isCommonChannel"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.wrappers._MessageVO"
  ]
}

### messenger.proto.bw_chat2.wrappers.CHAT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ARENA", 
    "UNIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.wrappers.ChannelProtoData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ChannelProtoData(chatType, settings)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "chatType", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.proto.bw_chat2.wrappers.ChannelProtoData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.wrappers.ChannelProtoData", 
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

### messenger.proto.bw_chat2.wrappers.ChannelProtoData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ChannelProtoData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.wrappers.ChannelProtoData", 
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

### messenger.proto.bw_chat2.wrappers.ChannelProtoData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ChannelProtoData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.wrappers.ChannelProtoData", 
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

### messenger.proto.bw_chat2.wrappers.ChannelProtoData.chatType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.wrappers.ChannelProtoData"
}

### messenger.proto.bw_chat2.wrappers.ChannelProtoData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.wrappers.ChannelProtoData"
}

### messenger.proto.bw_chat2.wrappers.ClanInfo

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

### messenger.proto.bw_chat2.wrappers.ClanInfo.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.wrappers.ClanInfo", 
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

### messenger.proto.bw_chat2.wrappers.ClanInfo.isInClan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.wrappers.ClanInfo", 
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

### messenger.proto.bw_chat2.wrappers.ClanInfo.update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.wrappers.ClanInfo", 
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

### messenger.proto.bw_chat2.wrappers.IDataFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "broadcastArgs", 
    "historyIter", 
    "messageVO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.wrappers.IDataFactory.broadcastArgs

- Kind: method
- Signature: (self, text, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.wrappers.IDataFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/wrappers.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.wrappers.IDataFactory.historyIter

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.wrappers.IDataFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/wrappers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.wrappers.IDataFactory.messageVO

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.wrappers.IDataFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/wrappers.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.wrappers.SearchResultIterator

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/wrappers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.wrappers.SharedUserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_gos", 
    "clear", 
    "getGOS", 
    "isOnline", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.LobbyUserEntity"
  ]
}

### messenger.proto.bw_chat2.wrappers.SharedUserEntity.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.wrappers.SharedUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.wrappers.SharedUserEntity.getGOS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.wrappers.SharedUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.wrappers.SharedUserEntity.isOnline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.wrappers.SharedUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.wrappers.SharedUserEntity.update

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.wrappers.SharedUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.proto.bw_chat2.wrappers.UnitDataFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "broadcastArgs", 
    "historyIter", 
    "messageVO"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.wrappers.IDataFactory"
  ]
}

### messenger.proto.bw_chat2.wrappers.UnitDataFactory.broadcastArgs

- Kind: method
- Signature: (self, text, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.wrappers.UnitDataFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/wrappers.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.wrappers.UnitDataFactory.historyIter

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.wrappers.UnitDataFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/wrappers.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.wrappers.UnitDataFactory.messageVO

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.wrappers.UnitDataFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/wrappers.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.wrappers.UnitHistoryIterator

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/wrappers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.wrappers.UnitMessageVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.bw_chat2.wrappers._MessageVO"
  ]
}

### messenger.proto.bw_chat2.wrappers._MessageVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "accountDBID", 
    "accountName", 
    "avatarSessionID", 
    "sentAt", 
    "text", 
    "vehicleID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.wrappers.long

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

### messenger.proto.bw_chat2.wrappers.makeLocalServerTime

- Kind: function
- Signature: (serverTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "serverTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.wrappers.messageArgs

- Kind: function
- Signature: (int32Arg1=0, int64Arg1=0, floatArg1=0, strArg1=, strArg2=, int8Arg1=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "int32Arg1", 
      "int64Arg1", 
      "floatArg1", 
      "strArg1", 
      "strArg2", 
      "int8Arg1"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      "", 
      "", 
      "0"
    ], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.wrappers.namedtuple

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

### messenger.proto.bw_chat2.wrappers.unicode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.bw_chat2.wrappers.ArenaDataFactory — DECLARES_METHOD → messenger.proto.bw_chat2.wrappers.ArenaDataFactory.broadcastArgs (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.ArenaDataFactory — DECLARES_METHOD → messenger.proto.bw_chat2.wrappers.ArenaDataFactory.historyIter (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.ArenaDataFactory — DECLARES_METHOD → messenger.proto.bw_chat2.wrappers.ArenaDataFactory.messageVO (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.ArenaDataFactory — INHERITS → messenger.proto.bw_chat2.wrappers.IDataFactory (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.ArenaMessageVO — INHERITS → messenger.proto.bw_chat2.wrappers._MessageVO (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.CHAT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.ChannelProtoData — DECLARES_METHOD → messenger.proto.bw_chat2.wrappers.ChannelProtoData._asdict (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.ChannelProtoData — DECLARES_METHOD → messenger.proto.bw_chat2.wrappers.ChannelProtoData._make (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.ChannelProtoData — DECLARES_METHOD → messenger.proto.bw_chat2.wrappers.ChannelProtoData._replace (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.ChannelProtoData — DECLARES_PROPERTY → messenger.proto.bw_chat2.wrappers.ChannelProtoData.chatType (Runtime property descriptor)
- messenger.proto.bw_chat2.wrappers.ChannelProtoData — DECLARES_PROPERTY → messenger.proto.bw_chat2.wrappers.ChannelProtoData.settings (Runtime property descriptor)
- messenger.proto.bw_chat2.wrappers.ChannelProtoData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.ClanInfo — DECLARES_METHOD → messenger.proto.bw_chat2.wrappers.ClanInfo.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.ClanInfo — DECLARES_METHOD → messenger.proto.bw_chat2.wrappers.ClanInfo.isInClan (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.ClanInfo — DECLARES_METHOD → messenger.proto.bw_chat2.wrappers.ClanInfo.update (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.ClanInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.IDataFactory — DECLARES_METHOD → messenger.proto.bw_chat2.wrappers.IDataFactory.broadcastArgs (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.IDataFactory — DECLARES_METHOD → messenger.proto.bw_chat2.wrappers.IDataFactory.historyIter (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.IDataFactory — DECLARES_METHOD → messenger.proto.bw_chat2.wrappers.IDataFactory.messageVO (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.IDataFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.SharedUserEntity — DECLARES_METHOD → messenger.proto.bw_chat2.wrappers.SharedUserEntity.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.SharedUserEntity — DECLARES_METHOD → messenger.proto.bw_chat2.wrappers.SharedUserEntity.getGOS (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.SharedUserEntity — DECLARES_METHOD → messenger.proto.bw_chat2.wrappers.SharedUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.SharedUserEntity — DECLARES_METHOD → messenger.proto.bw_chat2.wrappers.SharedUserEntity.update (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.SharedUserEntity — INHERITS → messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.UnitDataFactory — DECLARES_METHOD → messenger.proto.bw_chat2.wrappers.UnitDataFactory.broadcastArgs (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.UnitDataFactory — DECLARES_METHOD → messenger.proto.bw_chat2.wrappers.UnitDataFactory.historyIter (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.UnitDataFactory — DECLARES_METHOD → messenger.proto.bw_chat2.wrappers.UnitDataFactory.messageVO (Runtime class dictionary)
- messenger.proto.bw_chat2.wrappers.UnitDataFactory — INHERITS → messenger.proto.bw_chat2.wrappers.IDataFactory (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.UnitMessageVO — INHERITS → messenger.proto.bw_chat2.wrappers._MessageVO (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers._MessageVO — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.long — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- messenger.proto.bw_chat2.wrappers — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- messenger.proto.bw_chat2.wrappers — IMPORTS → gui.shared.utils.transport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:47Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 35 relationships.
