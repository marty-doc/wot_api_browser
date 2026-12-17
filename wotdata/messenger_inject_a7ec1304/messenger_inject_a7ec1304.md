# messenger.inject runtime API

- Module: messenger.inject
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:13Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### messenger.inject

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "MessengerEntry", 
    "absolute_import", 
    "channelsCtrlProperty", 
    "messengerEntryProperty"
  ]
}

### messenger.inject.channelsCtrlProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### messenger.inject.messengerEntryProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.inject.channelsCtrlProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- messenger.inject.messengerEntryProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- messenger.inject — IMPORTS → messenger.MessengerEntry (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:13Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.
