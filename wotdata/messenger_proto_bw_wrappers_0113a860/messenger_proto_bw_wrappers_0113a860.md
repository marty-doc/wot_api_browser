# messenger.proto.bw.wrappers runtime API

- Module: messenger.proto.bw.wrappers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:30Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### messenger.proto.bw.wrappers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ChannelDataWrapper", 
    "ChatActionWrapper", 
    "SYS_MESSAGE_IMPORTANCE", 
    "ServiceChannelMessage", 
    "_ChannelData", 
    "_ChatActionData", 
    "_ServiceChannelData", 
    "_time", 
    "absolute_import", 
    "namedtuple", 
    "unicode"
  ]
}

### messenger.proto.bw.wrappers.ChannelDataWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.bw.wrappers._ChannelData"
  ]
}

### messenger.proto.bw.wrappers.ChatActionWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.bw.wrappers._ChatActionData"
  ]
}

### messenger.proto.bw.wrappers.ServiceChannelMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fromChatAction", 
    "isHighImportance"
  ], 
  "bases": [
    "messenger.proto.bw.wrappers._ServiceChannelData"
  ]
}

### messenger.proto.bw.wrappers.ServiceChannelMessage.fromChatAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.wrappers.ServiceChannelMessage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "chatAction", 
      "personal"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/proto/bw/wrappers.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.wrappers.ServiceChannelMessage.isHighImportance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers.ServiceChannelMessage"
}

### messenger.proto.bw.wrappers._ChannelData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ChannelData(id, channelName, owner, ownerName, isReadOnly, isSystem, isSecured, greeting, flags, notifyFlags)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "channelName", 
    "flags", 
    "greeting", 
    "id", 
    "isReadOnly", 
    "isSecured", 
    "isSystem", 
    "notifyFlags", 
    "owner", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.proto.bw.wrappers._ChannelData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.wrappers._ChannelData", 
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

### messenger.proto.bw.wrappers._ChannelData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ChannelData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.wrappers._ChannelData", 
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

### messenger.proto.bw.wrappers._ChannelData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ChannelData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.wrappers._ChannelData", 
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

### messenger.proto.bw.wrappers._ChannelData.channelName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

### messenger.proto.bw.wrappers._ChannelData.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

### messenger.proto.bw.wrappers._ChannelData.greeting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

### messenger.proto.bw.wrappers._ChannelData.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

### messenger.proto.bw.wrappers._ChannelData.isReadOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

### messenger.proto.bw.wrappers._ChannelData.isSecured

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

### messenger.proto.bw.wrappers._ChannelData.isSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

### messenger.proto.bw.wrappers._ChannelData.notifyFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

### messenger.proto.bw.wrappers._ChannelData.owner

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

### messenger.proto.bw.wrappers._ChannelData.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChannelData"
}

### messenger.proto.bw.wrappers._ChatActionData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ChatActionData(action, channel, actionResponse, group, originator, originatorNickName, requestID, time, sentTime, flags)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "action", 
    "actionResponse", 
    "channel", 
    "flags", 
    "group", 
    "originator", 
    "originatorNickName", 
    "requestID", 
    "sentTime", 
    "time"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.proto.bw.wrappers._ChatActionData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData", 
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

### messenger.proto.bw.wrappers._ChatActionData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ChatActionData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData", 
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

### messenger.proto.bw.wrappers._ChatActionData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ChatActionData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData", 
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

### messenger.proto.bw.wrappers._ChatActionData.action

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

### messenger.proto.bw.wrappers._ChatActionData.actionResponse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

### messenger.proto.bw.wrappers._ChatActionData.channel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

### messenger.proto.bw.wrappers._ChatActionData.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

### messenger.proto.bw.wrappers._ChatActionData.group

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

### messenger.proto.bw.wrappers._ChatActionData.originator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

### messenger.proto.bw.wrappers._ChatActionData.originatorNickName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

### messenger.proto.bw.wrappers._ChatActionData.requestID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

### messenger.proto.bw.wrappers._ChatActionData.sentTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

### messenger.proto.bw.wrappers._ChatActionData.time

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ChatActionData"
}

### messenger.proto.bw.wrappers._ServiceChannelData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ServiceChannelData(messageId, userId, type, importance, active, personal, sentTime, startedAt, finishedAt, createdAt, data)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "active", 
    "createdAt", 
    "data", 
    "finishedAt", 
    "importance", 
    "messageId", 
    "personal", 
    "sentTime", 
    "startedAt", 
    "type", 
    "userId"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.proto.bw.wrappers._ServiceChannelData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData", 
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

### messenger.proto.bw.wrappers._ServiceChannelData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ServiceChannelData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData", 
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

### messenger.proto.bw.wrappers._ServiceChannelData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ServiceChannelData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData", 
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

### messenger.proto.bw.wrappers._ServiceChannelData.active

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

### messenger.proto.bw.wrappers._ServiceChannelData.createdAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

### messenger.proto.bw.wrappers._ServiceChannelData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

### messenger.proto.bw.wrappers._ServiceChannelData.finishedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

### messenger.proto.bw.wrappers._ServiceChannelData.importance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

### messenger.proto.bw.wrappers._ServiceChannelData.messageId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

### messenger.proto.bw.wrappers._ServiceChannelData.personal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

### messenger.proto.bw.wrappers._ServiceChannelData.sentTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

### messenger.proto.bw.wrappers._ServiceChannelData.startedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

### messenger.proto.bw.wrappers._ServiceChannelData.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

### messenger.proto.bw.wrappers._ServiceChannelData.userId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.wrappers._ServiceChannelData"
}

### messenger.proto.bw.wrappers.namedtuple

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

### messenger.proto.bw.wrappers.unicode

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

- messenger.proto.bw.wrappers.ChannelDataWrapper — INHERITS → messenger.proto.bw.wrappers._ChannelData (Runtime class __bases__)
- messenger.proto.bw.wrappers.ChatActionWrapper — INHERITS → messenger.proto.bw.wrappers._ChatActionData (Runtime class __bases__)
- messenger.proto.bw.wrappers.ServiceChannelMessage — DECLARES_METHOD → messenger.proto.bw.wrappers.ServiceChannelMessage.fromChatAction (Runtime class dictionary)
- messenger.proto.bw.wrappers.ServiceChannelMessage — DECLARES_PROPERTY → messenger.proto.bw.wrappers.ServiceChannelMessage.isHighImportance (Runtime property descriptor)
- messenger.proto.bw.wrappers.ServiceChannelMessage — INHERITS → messenger.proto.bw.wrappers._ServiceChannelData (Runtime class __bases__)
- messenger.proto.bw.wrappers._ChannelData — DECLARES_METHOD → messenger.proto.bw.wrappers._ChannelData._asdict (Runtime class dictionary)
- messenger.proto.bw.wrappers._ChannelData — DECLARES_METHOD → messenger.proto.bw.wrappers._ChannelData._make (Runtime class dictionary)
- messenger.proto.bw.wrappers._ChannelData — DECLARES_METHOD → messenger.proto.bw.wrappers._ChannelData._replace (Runtime class dictionary)
- messenger.proto.bw.wrappers._ChannelData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ChannelData.channelName (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChannelData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ChannelData.flags (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChannelData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ChannelData.greeting (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChannelData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ChannelData.id (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChannelData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ChannelData.isReadOnly (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChannelData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ChannelData.isSecured (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChannelData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ChannelData.isSystem (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChannelData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ChannelData.notifyFlags (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChannelData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ChannelData.owner (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChannelData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ChannelData.ownerName (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChannelData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.proto.bw.wrappers._ChatActionData — DECLARES_METHOD → messenger.proto.bw.wrappers._ChatActionData._asdict (Runtime class dictionary)
- messenger.proto.bw.wrappers._ChatActionData — DECLARES_METHOD → messenger.proto.bw.wrappers._ChatActionData._make (Runtime class dictionary)
- messenger.proto.bw.wrappers._ChatActionData — DECLARES_METHOD → messenger.proto.bw.wrappers._ChatActionData._replace (Runtime class dictionary)
- messenger.proto.bw.wrappers._ChatActionData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ChatActionData.action (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChatActionData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ChatActionData.actionResponse (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChatActionData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ChatActionData.channel (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChatActionData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ChatActionData.flags (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChatActionData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ChatActionData.group (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChatActionData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ChatActionData.originator (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChatActionData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ChatActionData.originatorNickName (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChatActionData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ChatActionData.requestID (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChatActionData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ChatActionData.sentTime (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChatActionData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ChatActionData.time (Runtime property descriptor)
- messenger.proto.bw.wrappers._ChatActionData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.proto.bw.wrappers._ServiceChannelData — DECLARES_METHOD → messenger.proto.bw.wrappers._ServiceChannelData._asdict (Runtime class dictionary)
- messenger.proto.bw.wrappers._ServiceChannelData — DECLARES_METHOD → messenger.proto.bw.wrappers._ServiceChannelData._make (Runtime class dictionary)
- messenger.proto.bw.wrappers._ServiceChannelData — DECLARES_METHOD → messenger.proto.bw.wrappers._ServiceChannelData._replace (Runtime class dictionary)
- messenger.proto.bw.wrappers._ServiceChannelData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ServiceChannelData.active (Runtime property descriptor)
- messenger.proto.bw.wrappers._ServiceChannelData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ServiceChannelData.createdAt (Runtime property descriptor)
- messenger.proto.bw.wrappers._ServiceChannelData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ServiceChannelData.data (Runtime property descriptor)
- messenger.proto.bw.wrappers._ServiceChannelData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ServiceChannelData.finishedAt (Runtime property descriptor)
- messenger.proto.bw.wrappers._ServiceChannelData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ServiceChannelData.importance (Runtime property descriptor)
- messenger.proto.bw.wrappers._ServiceChannelData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ServiceChannelData.messageId (Runtime property descriptor)
- messenger.proto.bw.wrappers._ServiceChannelData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ServiceChannelData.personal (Runtime property descriptor)
- messenger.proto.bw.wrappers._ServiceChannelData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ServiceChannelData.sentTime (Runtime property descriptor)
- messenger.proto.bw.wrappers._ServiceChannelData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ServiceChannelData.startedAt (Runtime property descriptor)
- messenger.proto.bw.wrappers._ServiceChannelData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ServiceChannelData.type (Runtime property descriptor)
- messenger.proto.bw.wrappers._ServiceChannelData — DECLARES_PROPERTY → messenger.proto.bw.wrappers._ServiceChannelData.userId (Runtime property descriptor)
- messenger.proto.bw.wrappers._ServiceChannelData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.proto.bw.wrappers.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- messenger.proto.bw.wrappers — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:30Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 50 relationships.
