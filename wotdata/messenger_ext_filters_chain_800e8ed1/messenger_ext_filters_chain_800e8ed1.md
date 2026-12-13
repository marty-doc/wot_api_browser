# messenger.ext.filters.chain runtime API

- Module: messenger.ext.filters.chain
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:05Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### messenger.ext.filters.chain

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "attribute_count": 16, 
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
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

### messenger.ext.filters.chain.FiltersChain._FiltersChain__doRemoveOutFilter

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

### messenger.ext.filters.chain.FiltersChain._FiltersChain__getInFilterByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

### messenger.ext.filters.chain.FiltersChain._FiltersChain__prepareInFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

### messenger.ext.filters.chain.FiltersChain._FiltersChain__prepareOutFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

### messenger.ext.filters.chain.FiltersChain.addFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

### messenger.ext.filters.chain.FiltersChain.chainIn

- Kind: method
- Signature: (self, senderID, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

### messenger.ext.filters.chain.FiltersChain.chainOut

- Kind: method
- Signature: (self, text, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

### messenger.ext.filters.chain.FiltersChain.hasFilter

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

### messenger.ext.filters.chain.FiltersChain.removeFilter

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

### messenger.ext.filters.chain.FiltersChain.reset

- Kind: method
- Signature: (self, contactId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.filters.chain.FiltersChain"
}

### messenger.ext.filters.chain.IIncomingMessageFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "messenger.ext.filters.chain.IIncomingMessageFilter"
}

### messenger.ext.filters.chain.IOutgoingMessageFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "messenger.ext.filters.chain.IOutgoingMessageFilter"
}

### messenger.ext.filters.chain.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.ext.filters.chain.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.ext.filters.chain.filter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ifilter(function or None, sequence) --> ifilter object

Return those items of sequence for which function(item) is true.
If function is None, return the items that are true.

Attributes JSON:
{
  "attribute_count": 5, 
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

- 2026-12-13T12:34:05Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 17 relationships.
