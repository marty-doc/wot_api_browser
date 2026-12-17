# messenger.proto.xmpp.decorators runtime API

- Module: messenger.proto.xmpp.decorators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:11Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.decorators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "CLIENT_ERROR_ID", 
    "ClientError", 
    "ClientHolder", 
    "LOG_WARNING", 
    "QUERY_SIGN", 
    "_QUERY_OPT_SIGNS", 
    "_QUERY_SIGN_VALIDATORS", 
    "_validateAccountName", 
    "_validateDatabaseID", 
    "_validateGroupName", 
    "_validateNoteText", 
    "_validateOptionalGroupName", 
    "_validateShadowMode", 
    "absolute_import", 
    "local_query", 
    "validateAccountName", 
    "xmpp_query", 
    "xmpp_string_utils"
  ]
}

### messenger.proto.xmpp.decorators.CLIENT_ERROR_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "COOLDOWN", 
    "DBID_INVALID", 
    "GENERIC", 
    "LOCKED", 
    "NAME_EMPTY", 
    "NAME_INVALID", 
    "NOT_CONNECTED", 
    "NOT_SUPPORTED", 
    "WAITING_BEFORE_START", 
    "WRONG_ARGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.decorators.ClientError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_error", 
    "_kwargs", 
    "createError", 
    "getErrorID", 
    "getErrorName", 
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatError"
  ]
}

### messenger.proto.xmpp.decorators.ClientError.createError

- Kind: method
- Signature: (self, errorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.decorators.ClientError", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.decorators.ClientError.getErrorID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.decorators.ClientError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.decorators.ClientError.getErrorName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.decorators.ClientError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.decorators.ClientError.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.decorators.ClientError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.decorators.ClientHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_clearClient", 
    "_client", 
    "_setClient", 
    "client"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.decorators.ClientHolder._clearClient

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.decorators.ClientHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.decorators.ClientHolder._client

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.decorators.ClientHolder", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16471, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.xmpp.decorators.ClientHolder._setClient

- Kind: method
- Signature: (cls, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.decorators.ClientHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "client"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.decorators.ClientHolder.client

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.decorators.ClientHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.decorators.LOG_WARNING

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

### messenger.proto.xmpp.decorators.QUERY_SIGN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACCOUNT_NAME", 
    "DATABASE_ID", 
    "GROUP_NAME", 
    "NOTE_TEXT", 
    "OPT_GROUP_NAME", 
    "SHADOW_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.decorators._validateAccountName

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.decorators._validateDatabaseID

- Kind: function
- Signature: (dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.decorators._validateGroupName

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.decorators._validateNoteText

- Kind: function
- Signature: (note)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "note"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.decorators._validateOptionalGroupName

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.decorators._validateShadowMode

- Kind: function
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.decorators.local_query

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_sign", 
    "_validate"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
  ]
}

### messenger.proto.xmpp.decorators.local_query._validate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.decorators.local_query", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.xmpp.decorators.validateAccountName

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/__init__.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.decorators.xmpp_query

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "messenger.proto.xmpp.decorators.local_query"
  ]
}

### messenger.proto.xmpp.decorators.xmpp_query._validate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.decorators.xmpp_query", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.decorators.CLIENT_ERROR_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.decorators.ClientError — DECLARES_METHOD → messenger.proto.xmpp.decorators.ClientError.createError (Runtime class dictionary)
- messenger.proto.xmpp.decorators.ClientError — DECLARES_METHOD → messenger.proto.xmpp.decorators.ClientError.getErrorID (Runtime class dictionary)
- messenger.proto.xmpp.decorators.ClientError — DECLARES_METHOD → messenger.proto.xmpp.decorators.ClientError.getErrorName (Runtime class dictionary)
- messenger.proto.xmpp.decorators.ClientError — DECLARES_METHOD → messenger.proto.xmpp.decorators.ClientError.getMessage (Runtime class dictionary)
- messenger.proto.xmpp.decorators.ClientError — INHERITS → messenger.proto.interfaces.IChatError (Runtime class __bases__)
- messenger.proto.xmpp.decorators.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.decorators.ClientHolder._clearClient (Runtime class dictionary)
- messenger.proto.xmpp.decorators.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.decorators.ClientHolder._client (Runtime class dictionary)
- messenger.proto.xmpp.decorators.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.decorators.ClientHolder._setClient (Runtime class dictionary)
- messenger.proto.xmpp.decorators.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.decorators.ClientHolder.client (Runtime class dictionary)
- messenger.proto.xmpp.decorators.ClientHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.decorators.QUERY_SIGN — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.decorators.local_query — DECLARES_METHOD → messenger.proto.xmpp.decorators.local_query._validate (Runtime class dictionary)
- messenger.proto.xmpp.decorators.local_query — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.decorators.xmpp_query — DECLARES_METHOD → messenger.proto.xmpp.decorators.xmpp_query._validate (Runtime class dictionary)
- messenger.proto.xmpp.decorators.xmpp_query — INHERITS → messenger.proto.xmpp.decorators.local_query (Runtime class __bases__)
- messenger.proto.xmpp.decorators — IMPORTS → messenger.proto.xmpp.xmpp_string_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:11Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 17 relationships.
