# festivity.dummy.df_processor runtime API

- Module: festivity.dummy.df_processor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:15Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### festivity.dummy.df_processor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BaseFestivityProcessor", 
    "DummyCommandsProcessor", 
    "absolute_import"
  ]
}

### festivity.dummy.df_processor.BaseFestivityProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_perform", 
    "setCommandProxy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### festivity.dummy.df_processor.BaseFestivityProcessor._perform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "festivity.dummy.df_processor.BaseFestivityProcessor"
}

### festivity.dummy.df_processor.BaseFestivityProcessor.setCommandProxy

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "festivity.dummy.df_processor.BaseFestivityProcessor"
}

### festivity.dummy.df_processor.DummyCommandsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "festivity.base.BaseFestivityProcessor"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- festivity.dummy.df_processor.BaseFestivityProcessor — DECLARES_METHOD → festivity.dummy.df_processor.BaseFestivityProcessor._perform (Runtime class dictionary)
- festivity.dummy.df_processor.BaseFestivityProcessor — DECLARES_METHOD → festivity.dummy.df_processor.BaseFestivityProcessor.setCommandProxy (Runtime class dictionary)
- festivity.dummy.df_processor.BaseFestivityProcessor — INHERITS → __builtin__.object (Runtime class __bases__)
- festivity.dummy.df_processor.DummyCommandsProcessor — INHERITS → festivity.base.BaseFestivityProcessor (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:28Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
