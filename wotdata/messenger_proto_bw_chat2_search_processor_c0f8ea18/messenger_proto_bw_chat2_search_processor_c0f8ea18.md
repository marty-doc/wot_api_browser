# messenger.proto.bw_chat2.search_processor runtime API

- Module: messenger.proto.bw_chat2.search_processor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:42Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### messenger.proto.bw_chat2.search_processor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "LOG_WARNING", 
    "PROTO_TYPE", 
    "SearchProcessor", 
    "SearchUsersProcessor", 
    "absolute_import", 
    "checkAccountName", 
    "errors", 
    "g_messengerEvents", 
    "limits", 
    "proto_getter"
  ]
}

### messenger.proto.bw_chat2.search_processor.LOG_WARNING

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

### messenger.proto.bw_chat2.search_processor.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_invokeHandlerMethod", 
    "_makeRequestID", 
    "_onExcludeFromSearch", 
    "_onSearchFailed", 
    "_onSearchTokenComplete", 
    "addHandler", 
    "find", 
    "fini", 
    "getSearchCoolDown", 
    "getSearchResultLimit", 
    "init", 
    "removeHandler"
  ], 
  "bases": [
    "messenger.proto.interfaces.ISearchProcessor"
  ]
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor._invokeHandlerMethod

- Kind: method
- Signature: (self, methodName, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "methodName"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/search_processor.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor._makeRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/search_processor.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor._onExcludeFromSearch

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/search_processor.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor._onSearchFailed

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/search_processor.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor._onSearchTokenComplete

- Kind: method
- Signature: (self, requestID, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestID", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/search_processor.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor.addHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/search_processor.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor.find

- Kind: method
- Signature: (self, token, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/search_processor.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/search_processor.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor.getSearchCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/search_processor.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor.getSearchResultLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/search_processor.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/search_processor.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor.removeHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/search_processor.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SearchUsersProcessor__um_onSearchTokenComplete", 
    "_SearchUsersProcessor__um_onSearchTokenFailed", 
    "find", 
    "fini", 
    "getSearchCoolDown", 
    "getSearchResultLimit", 
    "init", 
    "proto"
  ], 
  "bases": [
    "messenger.proto.search_processor.SearchProcessor"
  ]
}

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor._SearchUsersProcessor__um_onSearchTokenComplete

- Kind: method
- Signature: (self, requestID, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchUsersProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestID", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/search_processor.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor._SearchUsersProcessor__um_onSearchTokenFailed

- Kind: method
- Signature: (self, requestID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchUsersProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestID", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/search_processor.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.find

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchUsersProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "token", 
      "onlineMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/search_processor.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchUsersProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/search_processor.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.getSearchCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchUsersProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/search_processor.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.getSearchResultLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchUsersProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/search_processor.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchUsersProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/search_processor.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.search_processor.checkAccountName

- Kind: function
- Signature: (token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/__init__.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.search_processor.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### messenger.proto.bw_chat2.search_processor.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.proto_getter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 200, 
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

- messenger.proto.bw_chat2.search_processor.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.bw_chat2.search_processor.SearchProcessor._invokeHandlerMethod (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.bw_chat2.search_processor.SearchProcessor._makeRequestID (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.bw_chat2.search_processor.SearchProcessor._onExcludeFromSearch (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.bw_chat2.search_processor.SearchProcessor._onSearchFailed (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.bw_chat2.search_processor.SearchProcessor._onSearchTokenComplete (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.bw_chat2.search_processor.SearchProcessor.addHandler (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.bw_chat2.search_processor.SearchProcessor.find (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.bw_chat2.search_processor.SearchProcessor.fini (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.bw_chat2.search_processor.SearchProcessor.getSearchCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.bw_chat2.search_processor.SearchProcessor.getSearchResultLimit (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.bw_chat2.search_processor.SearchProcessor.init (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.bw_chat2.search_processor.SearchProcessor.removeHandler (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchProcessor — INHERITS → messenger.proto.interfaces.ISearchProcessor (Runtime class __bases__)
- messenger.proto.bw_chat2.search_processor.SearchUsersProcessor — DECLARES_METHOD → messenger.proto.bw_chat2.search_processor.SearchUsersProcessor._SearchUsersProcessor__um_onSearchTokenComplete (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchUsersProcessor — DECLARES_METHOD → messenger.proto.bw_chat2.search_processor.SearchUsersProcessor._SearchUsersProcessor__um_onSearchTokenFailed (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchUsersProcessor — DECLARES_METHOD → messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.find (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchUsersProcessor — DECLARES_METHOD → messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.fini (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchUsersProcessor — DECLARES_METHOD → messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.getSearchCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchUsersProcessor — DECLARES_METHOD → messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.getSearchResultLimit (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchUsersProcessor — DECLARES_METHOD → messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.init (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.SearchUsersProcessor — INHERITS → messenger.proto.search_processor.SearchProcessor (Runtime class __bases__)
- messenger.proto.bw_chat2.search_processor.proto_getter — DECLARES_METHOD → messenger.proto.bw_chat2.search_processor.proto_getter.get (Runtime class dictionary)
- messenger.proto.bw_chat2.search_processor.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.proto.bw_chat2.search_processor — IMPORTS → messenger.proto.bw_chat2.errors (Runtime module namespace reference)
- messenger.proto.bw_chat2.search_processor — IMPORTS → messenger.proto.bw_chat2.limits (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:42Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 26 relationships.
