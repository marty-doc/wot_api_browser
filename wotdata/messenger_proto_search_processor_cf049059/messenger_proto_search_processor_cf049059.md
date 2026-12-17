# messenger.proto.search_processor runtime API

- Module: messenger.proto.search_processor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:59Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### messenger.proto.search_processor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "ISearchHandler", 
    "ISearchProcessor", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "SearchProcessor", 
    "SoftException", 
    "absolute_import", 
    "weakref"
  ]
}

### messenger.proto.search_processor.ISearchHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onExcludeFromSearch", 
    "onSearchComplete", 
    "onSearchFailed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.search_processor.ISearchHandler.onExcludeFromSearch

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.search_processor.ISearchHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.search_processor.ISearchHandler.onSearchComplete

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.search_processor.ISearchHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.search_processor.ISearchHandler.onSearchFailed

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.search_processor.ISearchHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.search_processor.ISearchProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addHandler", 
    "find", 
    "getSearchResultLimit", 
    "removeHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.search_processor.ISearchProcessor.addHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.search_processor.ISearchProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.search_processor.ISearchProcessor.find

- Kind: method
- Signature: (self, token, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.search_processor.ISearchProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.proto.search_processor.ISearchProcessor.getSearchResultLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.search_processor.ISearchProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.search_processor.ISearchProcessor.removeHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.search_processor.ISearchProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.search_processor.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.search_processor.LOG_ERROR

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
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.search_processor.SearchProcessor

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

### messenger.proto.search_processor.SearchProcessor._invokeHandlerMethod

- Kind: method
- Signature: (self, methodName, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.search_processor.SearchProcessor", 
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

### messenger.proto.search_processor.SearchProcessor._makeRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.search_processor.SearchProcessor", 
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

### messenger.proto.search_processor.SearchProcessor._onExcludeFromSearch

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.search_processor.SearchProcessor", 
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

### messenger.proto.search_processor.SearchProcessor._onSearchFailed

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.search_processor.SearchProcessor", 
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

### messenger.proto.search_processor.SearchProcessor._onSearchTokenComplete

- Kind: method
- Signature: (self, requestID, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.search_processor.SearchProcessor", 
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

### messenger.proto.search_processor.SearchProcessor.addHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.search_processor.SearchProcessor", 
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

### messenger.proto.search_processor.SearchProcessor.find

- Kind: method
- Signature: (self, token, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.search_processor.SearchProcessor", 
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

### messenger.proto.search_processor.SearchProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.search_processor.SearchProcessor", 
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

### messenger.proto.search_processor.SearchProcessor.getSearchCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.search_processor.SearchProcessor", 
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

### messenger.proto.search_processor.SearchProcessor.getSearchResultLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.search_processor.SearchProcessor", 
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

### messenger.proto.search_processor.SearchProcessor.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.search_processor.SearchProcessor", 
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

### messenger.proto.search_processor.SearchProcessor.removeHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.search_processor.SearchProcessor", 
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

### messenger.proto.search_processor.SoftException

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.search_processor.ISearchHandler — DECLARES_METHOD → messenger.proto.search_processor.ISearchHandler.onExcludeFromSearch (Runtime class dictionary)
- messenger.proto.search_processor.ISearchHandler — DECLARES_METHOD → messenger.proto.search_processor.ISearchHandler.onSearchComplete (Runtime class dictionary)
- messenger.proto.search_processor.ISearchHandler — DECLARES_METHOD → messenger.proto.search_processor.ISearchHandler.onSearchFailed (Runtime class dictionary)
- messenger.proto.search_processor.ISearchHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.search_processor.ISearchProcessor — DECLARES_METHOD → messenger.proto.search_processor.ISearchProcessor.addHandler (Runtime class dictionary)
- messenger.proto.search_processor.ISearchProcessor — DECLARES_METHOD → messenger.proto.search_processor.ISearchProcessor.find (Runtime class dictionary)
- messenger.proto.search_processor.ISearchProcessor — DECLARES_METHOD → messenger.proto.search_processor.ISearchProcessor.getSearchResultLimit (Runtime class dictionary)
- messenger.proto.search_processor.ISearchProcessor — DECLARES_METHOD → messenger.proto.search_processor.ISearchProcessor.removeHandler (Runtime class dictionary)
- messenger.proto.search_processor.ISearchProcessor — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.search_processor.SearchProcessor._invokeHandlerMethod (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.search_processor.SearchProcessor._makeRequestID (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.search_processor.SearchProcessor._onExcludeFromSearch (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.search_processor.SearchProcessor._onSearchFailed (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.search_processor.SearchProcessor._onSearchTokenComplete (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.search_processor.SearchProcessor.addHandler (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.search_processor.SearchProcessor.find (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.search_processor.SearchProcessor.fini (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.search_processor.SearchProcessor.getSearchCoolDown (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.search_processor.SearchProcessor.getSearchResultLimit (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.search_processor.SearchProcessor.init (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor — DECLARES_METHOD → messenger.proto.search_processor.SearchProcessor.removeHandler (Runtime class dictionary)
- messenger.proto.search_processor.SearchProcessor — INHERITS → messenger.proto.interfaces.ISearchProcessor (Runtime class __bases__)
- messenger.proto.search_processor.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- messenger.proto.search_processor — IMPORTS → BigWorld (Runtime module namespace reference)
- messenger.proto.search_processor — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:59Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 25 relationships.
