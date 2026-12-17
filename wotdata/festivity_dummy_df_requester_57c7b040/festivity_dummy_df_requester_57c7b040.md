# festivity.dummy.df_requester runtime API

- Module: festivity.dummy.df_requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:43Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### festivity.dummy.df_requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BaseFestivityRequester", 
    "DummyRequester", 
    "absolute_import"
  ]
}

### festivity.dummy.df_requester.BaseFestivityRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "dataKey"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester"
  ]
}

### festivity.dummy.df_requester.BaseFestivityRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "festivity.dummy.df_requester.BaseFestivityRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/festivity/base.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### festivity.dummy.df_requester.BaseFestivityRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "festivity.dummy.df_requester.BaseFestivityRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/festivity/base.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### festivity.dummy.df_requester.DummyRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "dataKey"
  ], 
  "bases": [
    "festivity.base.BaseFestivityRequester"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- festivity.dummy.df_requester.BaseFestivityRequester — DECLARES_METHOD → festivity.dummy.df_requester.BaseFestivityRequester._preprocessValidData (Runtime class dictionary)
- festivity.dummy.df_requester.BaseFestivityRequester — DECLARES_METHOD → festivity.dummy.df_requester.BaseFestivityRequester._requestCache (Runtime class dictionary)
- festivity.dummy.df_requester.BaseFestivityRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- festivity.dummy.df_requester.DummyRequester — INHERITS → festivity.base.BaseFestivityRequester (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:43Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
