# messenger.ext.filters.chain runtime API

- Module: messenger.ext.filters.chain
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:59Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### messenger.ext.filters.chain

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FiltersChain", 
    "IIncomingMessageFilter", 
    "IOutgoingMessageFilter", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "absolute_import", 
    "filter"
  ]
}

### messenger.ext.filters.chain.FiltersChain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_FiltersChain__doRemoveInFilter", 
    "_FiltersChain__doRemoveOutFilter", 
    "_FiltersChain__getInFilterByName", 
    "_FiltersChain__prepareInFilters", 
    "_FiltersChain__prepareOutFilters", 
    "addFilter", 
    "chainIn", 
    "chainOut", 
    "hasFilter", 
    "removeFilter", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.ext.filters.chain.FiltersChain._FiltersChain__doRemoveInFilter

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.FiltersChain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/chain.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.chain.FiltersChain._FiltersChain__doRemoveOutFilter

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.FiltersChain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/chain.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.chain.FiltersChain._FiltersChain__getInFilterByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.FiltersChain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/chain.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.chain.FiltersChain._FiltersChain__prepareInFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.FiltersChain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/chain.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.chain.FiltersChain._FiltersChain__prepareOutFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.FiltersChain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/chain.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.chain.FiltersChain.addFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.FiltersChain", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "filterObj", 
      "order", 
      "removed"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      ""
    ], 
    "filename": "scripts/client/messenger/ext/filters/chain.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.chain.FiltersChain.chainIn

- Kind: method
- Signature: (self, senderID, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.FiltersChain", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "senderID", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/chain.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.chain.FiltersChain.chainOut

- Kind: method
- Signature: (self, text, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.FiltersChain", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "text", 
      "limits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/chain.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.chain.FiltersChain.hasFilter

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.FiltersChain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/chain.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.chain.FiltersChain.removeFilter

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.FiltersChain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/chain.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.chain.FiltersChain.reset

- Kind: method
- Signature: (self, contactId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.FiltersChain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contactId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/chain.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.chain.IIncomingMessageFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.ext.filters.chain.IIncomingMessageFilter.filter

- Kind: method
- Signature: (self, senderID, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.IIncomingMessageFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "senderID", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/chain.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.chain.IOutgoingMessageFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.ext.filters.chain.IOutgoingMessageFilter.filter

- Kind: method
- Signature: (self, text, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.IOutgoingMessageFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "text", 
      "limits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/filters/chain.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.filters.chain.LOG_DEBUG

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

### messenger.ext.filters.chain.LOG_WARNING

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

### messenger.ext.filters.chain.filter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ifilter(function or None, sequence) --> ifilter object

Return those items of sequence for which function(item) is true.
If function is None, return the items that are true.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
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

- messenger.ext.filters.chain.FiltersChain — DECLARES_METHOD → messenger.ext.filters.chain.FiltersChain._FiltersChain__doRemoveInFilter (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain — DECLARES_METHOD → messenger.ext.filters.chain.FiltersChain._FiltersChain__doRemoveOutFilter (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain — DECLARES_METHOD → messenger.ext.filters.chain.FiltersChain._FiltersChain__getInFilterByName (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain — DECLARES_METHOD → messenger.ext.filters.chain.FiltersChain._FiltersChain__prepareInFilters (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain — DECLARES_METHOD → messenger.ext.filters.chain.FiltersChain._FiltersChain__prepareOutFilters (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain — DECLARES_METHOD → messenger.ext.filters.chain.FiltersChain.addFilter (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain — DECLARES_METHOD → messenger.ext.filters.chain.FiltersChain.chainIn (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain — DECLARES_METHOD → messenger.ext.filters.chain.FiltersChain.chainOut (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain — DECLARES_METHOD → messenger.ext.filters.chain.FiltersChain.hasFilter (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain — DECLARES_METHOD → messenger.ext.filters.chain.FiltersChain.removeFilter (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain — DECLARES_METHOD → messenger.ext.filters.chain.FiltersChain.reset (Runtime class dictionary)
- messenger.ext.filters.chain.FiltersChain — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.ext.filters.chain.IIncomingMessageFilter — DECLARES_METHOD → messenger.ext.filters.chain.IIncomingMessageFilter.filter (Runtime class dictionary)
- messenger.ext.filters.chain.IIncomingMessageFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.ext.filters.chain.IOutgoingMessageFilter — DECLARES_METHOD → messenger.ext.filters.chain.IOutgoingMessageFilter.filter (Runtime class dictionary)
- messenger.ext.filters.chain.IOutgoingMessageFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.ext.filters.chain.filter — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:59Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 17 relationships.
