# messenger.proto.bw_chat2.search_processor runtime API

- Module: messenger.proto.bw_chat2.search_processor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:24Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### messenger.proto.bw_chat2.search_processor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "callable": true
}

### messenger.proto.bw_chat2.search_processor.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "attribute_count": 16, 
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
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor._makeRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor._onExcludeFromSearch

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor._onSearchFailed

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor._onSearchTokenComplete

- Kind: method
- Signature: (self, requestID, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor.addHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor.find

- Kind: method
- Signature: (self, token, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor.getSearchCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor.getSearchResultLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

### messenger.proto.bw_chat2.search_processor.SearchProcessor.removeHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchProcessor"
}

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchUsersProcessor"
}

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor._SearchUsersProcessor__um_onSearchTokenFailed

- Kind: method
- Signature: (self, requestID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchUsersProcessor"
}

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.find

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchUsersProcessor"
}

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchUsersProcessor"
}

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.getSearchCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchUsersProcessor"
}

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.getSearchResultLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchUsersProcessor"
}

### messenger.proto.bw_chat2.search_processor.SearchUsersProcessor.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.search_processor.SearchUsersProcessor"
}

### messenger.proto.bw_chat2.search_processor.checkAccountName

- Kind: function
- Signature: (token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.bw_chat2.search_processor.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "messenger.proto.bw_chat2.search_processor.proto_getter"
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

- 2026-12-13T12:34:24Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 26 relationships.
