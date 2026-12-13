# messenger.proto.xmpp.xmpp_string_utils runtime API

- Module: messenger.proto.xmpp.xmpp_string_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:36Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.xmpp_string_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "CHANNEL_ERROR_ID", 
    "CHANNEL_LIMIT", 
    "CONTACT_ERROR_ID", 
    "CONTACT_LIMIT", 
    "ClientChannelError", 
    "ClientContactError", 
    "ClientIntLimitError", 
    "LIMIT_ERROR_ID", 
    "ResourcePrep", 
    "XmppStringPrepError", 
    "absolute_import", 
    "range", 
    "unicode_from_utf8", 
    "validateContactNote", 
    "validateRosterItemGroup", 
    "validateUserRoomName", 
    "validateUserRoomPwd", 
    "validateUserRoomPwdPair"
  ]
}

### messenger.proto.xmpp.xmpp_string_utils.CHANNEL_ERROR_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "NAME_ALREADY_EXISTS", 
    "NAME_EMPTY", 
    "NAME_INVALID", 
    "PASSWORDS_NOT_EQUALS", 
    "PASSWORD_EMPTY", 
    "PASSWORD_INVALID", 
    "RETYPE_EMPTY", 
    "RETYPE_INVALID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_string_utils.CHANNEL_LIMIT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "MAX_SEARCH_RESULTS", 
    "NAME_MAX_CHARS_COUNT", 
    "NAME_MIN_CHARS_COUNT", 
    "PWD_MAX_CHARS_COUNT", 
    "PWD_MIN_CHARS_COUNT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_string_utils.CONTACT_ERROR_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BLOCK_ITEM_EXISTS", 
    "BLOCK_ITEM_NOT_FOUND", 
    "CONTACT_ITEM_NOT_FOUND", 
    "FRIENDSHIP_APPROVED", 
    "FRIENDSHIP_CANCELED", 
    "FRIENDSHIP_RQ_PROCESS", 
    "GROUP_EMPTY", 
    "GROUP_EXISTS", 
    "GROUP_INVALID_NAME", 
    "GROUP_NOT_FOUND", 
    "MUTED_ITEM_NOT_FOUND", 
    "NOTE_EMPTY", 
    "NOTE_NOT_FOUND", 
    "ROSTER_ITEM_EXISTS", 
    "ROSTER_ITEM_NOT_FOUND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_string_utils.CONTACT_LIMIT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BLOCK_MAX_COUNT", 
    "GROUPS_MAX_COUNT", 
    "GROUP_MAX_LENGTH", 
    "GROUP_MIN_LENGTH", 
    "NOTES_PER_PAGE", 
    "NOTE_MAX_CHARS_COUNT", 
    "NOTE_MIN_CHARS_COUNT", 
    "ROSTER_MAX_COUNT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_string_utils.ClientChannelError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "createError"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientError"
  ]
}

### messenger.proto.xmpp.xmpp_string_utils.ClientChannelError.createError

- Kind: method
- Signature: (self, errorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_string_utils.ClientChannelError"
}

### messenger.proto.xmpp.xmpp_string_utils.ClientContactError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "createError"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientError"
  ]
}

### messenger.proto.xmpp.xmpp_string_utils.ClientContactError.createError

- Kind: method
- Signature: (self, errorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_string_utils.ClientContactError"
}

### messenger.proto.xmpp.xmpp_string_utils.ClientIntLimitError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "createError"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientError"
  ]
}

### messenger.proto.xmpp.xmpp_string_utils.ClientIntLimitError.createError

- Kind: method
- Signature: (self, errorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_string_utils.ClientIntLimitError"
}

### messenger.proto.xmpp.xmpp_string_utils.LIMIT_ERROR_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CHANNEL_INVALID_LENGTH", 
    "GROUP_INVALID_LENGTH", 
    "MAX_BLOCK_ITEMS", 
    "MAX_GROUP", 
    "MAX_ROSTER_ITEMS", 
    "NOTE_INVALID_LENGTH", 
    "PWD_INVALID_LENGTH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_string_utils.XmppStringPrepError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### messenger.proto.xmpp.xmpp_string_utils.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### messenger.proto.xmpp.xmpp_string_utils.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_string_utils.range"
}

### messenger.proto.xmpp.xmpp_string_utils.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_string_utils.range"
}

### messenger.proto.xmpp.xmpp_string_utils.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_string_utils.range"
}

### messenger.proto.xmpp.xmpp_string_utils.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.xmpp_string_utils.range"
}

### messenger.proto.xmpp.xmpp_string_utils.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.xmpp_string_utils.range"
}

### messenger.proto.xmpp.xmpp_string_utils.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.xmpp_string_utils.range"
}

### messenger.proto.xmpp.xmpp_string_utils.unicode_from_utf8

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.xmpp_string_utils.validateContactNote

- Kind: function
- Signature: (note)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.xmpp_string_utils.validateRosterItemGroup

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.xmpp_string_utils.validateUserRoomName

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.xmpp_string_utils.validateUserRoomPwd

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.xmpp_string_utils.validateUserRoomPwdPair

- Kind: function
- Signature: (password, retype)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.xmpp_string_utils.CHANNEL_ERROR_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_utils.CHANNEL_LIMIT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_utils.CONTACT_ERROR_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_utils.CONTACT_LIMIT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_utils.ClientChannelError — DECLARES_METHOD → messenger.proto.xmpp.xmpp_string_utils.ClientChannelError.createError (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_utils.ClientChannelError — INHERITS → messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_utils.ClientContactError — DECLARES_METHOD → messenger.proto.xmpp.xmpp_string_utils.ClientContactError.createError (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_utils.ClientContactError — INHERITS → messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_utils.ClientIntLimitError — DECLARES_METHOD → messenger.proto.xmpp.xmpp_string_utils.ClientIntLimitError.createError (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_utils.ClientIntLimitError — INHERITS → messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_utils.LIMIT_ERROR_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_utils.XmppStringPrepError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_string_utils.range — DECLARES_METHOD → messenger.proto.xmpp.xmpp_string_utils.range._newrange__getitem_slice (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_utils.range — DECLARES_METHOD → messenger.proto.xmpp.xmpp_string_utils.range.count (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_utils.range — DECLARES_METHOD → messenger.proto.xmpp.xmpp_string_utils.range.index (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_string_utils.range — DECLARES_PROPERTY → messenger.proto.xmpp.xmpp_string_utils.range.start (Runtime property descriptor)
- messenger.proto.xmpp.xmpp_string_utils.range — DECLARES_PROPERTY → messenger.proto.xmpp.xmpp_string_utils.range.step (Runtime property descriptor)
- messenger.proto.xmpp.xmpp_string_utils.range — DECLARES_PROPERTY → messenger.proto.xmpp.xmpp_string_utils.range.stop (Runtime property descriptor)
- messenger.proto.xmpp.xmpp_string_utils.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:36Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 19 relationships.
