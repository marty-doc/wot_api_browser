# messenger.proto.xmpp.xmpp_limits runtime API

- Module: messenger.proto.xmpp.xmpp_limits
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:50Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.xmpp_limits

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FindUserSearchLimits", 
    "IProtoLimits", 
    "IUserSearchLimits", 
    "MESSAGE_LIMIT", 
    "MessageLimits", 
    "USER_SEARCH_LIMITS", 
    "absolute_import"
  ]
}

### messenger.proto.xmpp.xmpp_limits.FindUserSearchLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getMaxResultSize", 
    "getRequestCooldown"
  ], 
  "bases": [
    "messenger.proto.interfaces.IUserSearchLimits"
  ]
}

### messenger.proto.xmpp.xmpp_limits.FindUserSearchLimits.getMaxResultSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_limits.FindUserSearchLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_limits.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_limits.FindUserSearchLimits.getRequestCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_limits.FindUserSearchLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_limits.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_limits.IProtoLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBroadcastCoolDown", 
    "getHistoryMaxLength", 
    "getMessageMaxLength"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_limits.IProtoLimits.getBroadcastCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_limits.IProtoLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_limits.IProtoLimits.getHistoryMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_limits.IProtoLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_limits.IProtoLimits.getMessageMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_limits.IProtoLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_limits.IUserSearchLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getMaxResultSize", 
    "getRequestCooldown"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.xmpp_limits.IUserSearchLimits.getMaxResultSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_limits.IUserSearchLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_limits.IUserSearchLimits.getRequestCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_limits.IUserSearchLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_limits.MESSAGE_LIMIT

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

### messenger.proto.xmpp.xmpp_limits.MessageLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBroadcastCoolDown", 
    "getHistoryMaxLength", 
    "getMessageMaxLength"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoLimits"
  ]
}

### messenger.proto.xmpp.xmpp_limits.MessageLimits.getBroadcastCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_limits.MessageLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_limits.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_limits.MessageLimits.getHistoryMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_limits.MessageLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_limits.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_limits.MessageLimits.getMessageMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.xmpp_limits.MessageLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_limits.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.xmpp_limits.USER_SEARCH_LIMITS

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.xmpp_limits.FindUserSearchLimits — DECLARES_METHOD → messenger.proto.xmpp.xmpp_limits.FindUserSearchLimits.getMaxResultSize (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_limits.FindUserSearchLimits — DECLARES_METHOD → messenger.proto.xmpp.xmpp_limits.FindUserSearchLimits.getRequestCooldown (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_limits.FindUserSearchLimits — INHERITS → messenger.proto.interfaces.IUserSearchLimits (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_limits.IProtoLimits — DECLARES_METHOD → messenger.proto.xmpp.xmpp_limits.IProtoLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_limits.IProtoLimits — DECLARES_METHOD → messenger.proto.xmpp.xmpp_limits.IProtoLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_limits.IProtoLimits — DECLARES_METHOD → messenger.proto.xmpp.xmpp_limits.IProtoLimits.getMessageMaxLength (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_limits.IProtoLimits — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_limits.IUserSearchLimits — DECLARES_METHOD → messenger.proto.xmpp.xmpp_limits.IUserSearchLimits.getMaxResultSize (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_limits.IUserSearchLimits — DECLARES_METHOD → messenger.proto.xmpp.xmpp_limits.IUserSearchLimits.getRequestCooldown (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_limits.IUserSearchLimits — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_limits.MESSAGE_LIMIT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_limits.MessageLimits — DECLARES_METHOD → messenger.proto.xmpp.xmpp_limits.MessageLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_limits.MessageLimits — DECLARES_METHOD → messenger.proto.xmpp.xmpp_limits.MessageLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_limits.MessageLimits — DECLARES_METHOD → messenger.proto.xmpp.xmpp_limits.MessageLimits.getMessageMaxLength (Runtime class dictionary)
- messenger.proto.xmpp.xmpp_limits.MessageLimits — INHERITS → messenger.proto.interfaces.IProtoLimits (Runtime class __bases__)
- messenger.proto.xmpp.xmpp_limits.USER_SEARCH_LIMITS — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:50Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 16 relationships.
