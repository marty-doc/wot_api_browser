# messenger.proto.xmpp.xmpp_constants runtime API

- Module: messenger.proto.xmpp.xmpp_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:48Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.xmpp_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "ANY_ITEM_LITERAL", 
    "CHANNEL_ERROR_ID", 
    "CHANNEL_ERROR_NAMES", 
    "CHANNEL_LIMIT", 
    "CONTACT_ERROR_ID", 
    "CONTACT_ERROR_NAMES", 
    "CONTACT_LIMIT", 
    "FORM_TYPE", 
    "IS_CHINA", 
    "IS_CLIENT", 
    "LIMIT_ERROR_ID", 
    "LIMIT_ERROR_NAMES", 
    "LOG_WARNING", 
    "MESSAGE_LIMIT", 
    "MUC_CREATION_ERROR", 
    "MUC_CREATION_ERROR_NAMES", 
    "MUC_STATUS", 
    "SERVICE_DISCO_FEATURE", 
    "USER_SEARCH_LIMITS", 
    "XMPP_BAN_COMPONENT", 
    "XMPP_ITEM_TYPE", 
    "XMPP_MUC_CHANNEL_TYPE", 
    "XMPP_MUC_USER_GUI_TYPE_OVERRIDE_TRIGGER", 
    "XMPP_MUC_USER_TEMPLATE_GROUPS", 
    "XMPP_MUC_USER_TYPE", 
    "XMPP_MUC_USER_TYPE_PRIORITY", 
    "_CHINA_USER_MESSAGE_COOLDOWN", 
    "_COOLDOWN_OFFSET", 
    "_DEFAULT_COOLDOWN", 
    "absolute_import", 
    "viewitems"
  ]
}

### messenger.proto.xmpp.xmpp_constants.ANY_ITEM_LITERAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### messenger.proto.xmpp.xmpp_constants.CHANNEL_ERROR_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### messenger.proto.xmpp.xmpp_constants.CHANNEL_LIMIT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### messenger.proto.xmpp.xmpp_constants.CONTACT_ERROR_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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

### messenger.proto.xmpp.xmpp_constants.CONTACT_LIMIT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### messenger.proto.xmpp.xmpp_constants.FORM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CANCEL", 
    "FORM", 
    "RANGE", 
    "RESULT", 
    "SUBMIT", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_constants.IS_CHINA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### messenger.proto.xmpp.xmpp_constants.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### messenger.proto.xmpp.xmpp_constants.LIMIT_ERROR_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### messenger.proto.xmpp.xmpp_constants.LOG_WARNING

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

### messenger.proto.xmpp.xmpp_constants.MESSAGE_LIMIT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COOLDOWN", 
    "HISTORY_MAX_LEN", 
    "MESSAGE_MAX_SIZE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_constants.MUC_CREATION_ERROR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "LIMIT_COUNT", 
    "LIMIT_NAME", 
    "LIMIT_PASS", 
    "NAME_EXISTS", 
    "UNDEFINED", 
    "WRONG_SYMBOL", 
    "WRONG_WORD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_constants.MUC_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CREATE_ROOM", 
    "INCLUDE_PRESENCE_STANZA", 
    "SELF_PRESENCE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_constants.SERVICE_DISCO_FEATURE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "MUC_PASSWORD_PROTECTED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_constants.USER_SEARCH_LIMITS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FIND_USERS_BY_NAME_MAX_RESULT_SIZE", 
    "FIND_USERS_BY_NAME_REQUEST_COOLDOWN_SEC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_constants.XMPP_BAN_COMPONENT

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

### messenger.proto.xmpp.xmpp_constants.XMPP_BAN_COMPONENT.fromString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_constants.XMPP_BAN_COMPONENT", 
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

### messenger.proto.xmpp.xmpp_constants.XMPP_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BLOCK_ITEM", 
    "BLOCK_ITEMS", 
    "EMPTY_ITEM", 
    "PERSISTENT_BLOCKING_LIST", 
    "ROSTER_BLOCK_ITEM", 
    "ROSTER_BLOCK_ITEMS", 
    "ROSTER_ITEM", 
    "ROSTER_ITEMS", 
    "ROSTER_LIST", 
    "SUB_PENDING", 
    "SUB_PENDING_ITEMS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_constants.XMPP_MUC_CHANNEL_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CLANS", 
    "STANDARD", 
    "UNKNOWN", 
    "USERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_constants.XMPP_MUC_USER_GUI_TYPE_OVERRIDE_TRIGGER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.xmpp.xmpp_constants.XMPP_MUC_USER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ADMIN", 
    "MEMBER", 
    "MODERATOR", 
    "NONE", 
    "OUTCAST", 
    "OWNER", 
    "PARTICIPANT", 
    "VISITOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_constants._CHINA_USER_MESSAGE_COOLDOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### messenger.proto.xmpp.xmpp_constants._COOLDOWN_OFFSET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### messenger.proto.xmpp.xmpp_constants._DEFAULT_COOLDOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### messenger.proto.xmpp.xmpp_constants.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.xmpp_constants.CHANNEL_ERROR_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.CHANNEL_LIMIT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.CONTACT_ERROR_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.CONTACT_LIMIT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.FORM_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.LIMIT_ERROR_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.MESSAGE_LIMIT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.MUC_CREATION_ERROR — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.MUC_STATUS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.SERVICE_DISCO_FEATURE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.USER_SEARCH_LIMITS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.XMPP_BAN_COMPONENT — DECLARES_METHOD → messenger.proto.xmpp.xmpp_constants.XMPP_BAN_COMPONENT.fromString (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_constants.XMPP_BAN_COMPONENT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.XMPP_ITEM_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.XMPP_MUC_CHANNEL_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_constants.XMPP_MUC_USER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:48Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 16 relationships.
