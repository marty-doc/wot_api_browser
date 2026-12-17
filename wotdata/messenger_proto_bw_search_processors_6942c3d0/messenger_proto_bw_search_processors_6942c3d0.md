# messenger.proto.bw.search_processors runtime API

- Module: messenger.proto.bw.search_processors
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:28Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### messenger.proto.bw.search_processors

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CHANNEL_SEARCH_RESULTS_LIMIT", 
    "PROTO_TYPE", 
    "SearchChannelsProcessor", 
    "SearchProcessor", 
    "SoftException", 
    "absolute_import", 
    "chat_shared", 
    "cooldown", 
    "proto_getter"
  ]
}

### messenger.proto.bw.search_processors.CHANNEL_SEARCH_RESULTS_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.bw.search_processors.PROTO_TYPE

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

### messenger.proto.bw.search_processors.SearchChannelsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_SearchChannelsProcessor__cm_onChannelExcludeFromSearch", 
    "_SearchChannelsProcessor__cm_onSearchTokenComplete", 
    "_SearchChannelsProcessor__cm_onSearchTokenFailed", 
    "find", 
    "fini", 
    "getChatCommand", 
    "getSearchCoolDown", 
    "getSearchResultLimit", 
    "init", 
    "isInCooldown", 
    "proto"
  ], 
  "bases": [
    "messenger.proto.search_processor.SearchProcessor"
  ]
}

### messenger.proto.bw.search_processors.SearchChannelsProcessor._SearchChannelsProcessor__cm_onChannelExcludeFromSearch

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchChannelsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/search_processors.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.search_processors.SearchChannelsProcessor._SearchChannelsProcessor__cm_onSearchTokenComplete

- Kind: method
- Signature: (self, requestID, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchChannelsProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestID", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/search_processors.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.search_processors.SearchChannelsProcessor._SearchChannelsProcessor__cm_onSearchTokenFailed

- Kind: method
- Signature: (self, requestID, actionResponse, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchChannelsProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "actionResponse", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/search_processors.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.search_processors.SearchChannelsProcessor.find

- Kind: method
- Signature: (self, token, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchChannelsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/search_processors.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.proto.bw.search_processors.SearchChannelsProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchChannelsProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/search_processors.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.search_processors.SearchChannelsProcessor.getChatCommand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchChannelsProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/search_processors.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.search_processors.SearchChannelsProcessor.getSearchCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchChannelsProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/search_processors.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.search_processors.SearchChannelsProcessor.getSearchResultLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchChannelsProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/search_processors.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.search_processors.SearchChannelsProcessor.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchChannelsProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/search_processors.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.search_processors.SearchChannelsProcessor.isInCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchChannelsProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/search_processors.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.search_processors.SearchProcessor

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

### messenger.proto.bw.search_processors.SearchProcessor._invokeHandlerMethod

- Kind: method
- Signature: (self, methodName, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor", 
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

### messenger.proto.bw.search_processors.SearchProcessor._makeRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor", 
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

### messenger.proto.bw.search_processors.SearchProcessor._onExcludeFromSearch

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor", 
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

### messenger.proto.bw.search_processors.SearchProcessor._onSearchFailed

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor", 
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

### messenger.proto.bw.search_processors.SearchProcessor._onSearchTokenComplete

- Kind: method
- Signature: (self, requestID, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor", 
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

### messenger.proto.bw.search_processors.SearchProcessor.addHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor", 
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

### messenger.proto.bw.search_processors.SearchProcessor.find

- Kind: method
- Signature: (self, token, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor", 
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

### messenger.proto.bw.search_processors.SearchProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor", 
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

### messenger.proto.bw.search_processors.SearchProcessor.getSearchCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor", 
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

### messenger.proto.bw.search_processors.SearchProcessor.getSearchResultLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor", 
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

### messenger.proto.bw.search_processors.SearchProcessor.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor", 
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

### messenger.proto.bw.search_processors.SearchProcessor.removeHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.SearchProcessor", 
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

### messenger.proto.bw.search_processors.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### messenger.proto.bw.search_processors.proto_getter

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

### messenger.proto.bw.search_processors.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.search_processors.proto_getter", 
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

- messenger.proto.bw.search_processors.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.search_processors.SearchChannelsProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchChannelsProcessor._SearchChannelsProcessor__cm_onChannelExcludeFromSearch (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchChannelsProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchChannelsProcessor._SearchChannelsProcessor__cm_onSearchTokenComplete (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchChannelsProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchChannelsProcessor._SearchChannelsProcessor__cm_onSearchTokenFailed (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchChannelsProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchChannelsProcessor.find (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchChannelsProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchChannelsProcessor.fini (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchChannelsProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchChannelsProcessor.getChatCommand (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchChannelsProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchChannelsProcessor.getSearchCoolDown (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchChannelsProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchChannelsProcessor.getSearchResultLimit (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchChannelsProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchChannelsProcessor.init (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchChannelsProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchChannelsProcessor.isInCooldown (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchChannelsProcessor — INHERITS → messenger.proto.search_processor.SearchProcessor (Runtime class __bases__)
- messenger.proto.bw.search_processors.SearchProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchProcessor._invokeHandlerMethod (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchProcessor._makeRequestID (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchProcessor._onExcludeFromSearch (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchProcessor._onSearchFailed (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchProcessor._onSearchTokenComplete (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchProcessor.addHandler (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchProcessor.find (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchProcessor.fini (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchProcessor.getSearchCoolDown (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchProcessor.getSearchResultLimit (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchProcessor.init (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor — DECLARES_METHOD → messenger.proto.bw.search_processors.SearchProcessor.removeHandler (Runtime class dictionary)
- messenger.proto.bw.search_processors.SearchProcessor — INHERITS → messenger.proto.interfaces.ISearchProcessor (Runtime class __bases__)
- messenger.proto.bw.search_processors.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- messenger.proto.bw.search_processors.proto_getter — DECLARES_METHOD → messenger.proto.bw.search_processors.proto_getter.get (Runtime class dictionary)
- messenger.proto.bw.search_processors.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.proto.bw.search_processors — IMPORTS → chat_shared (Runtime module namespace reference)
- messenger.proto.bw.search_processors — IMPORTS → messenger.proto.bw.cooldown (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:28Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 30 relationships.
