# gui.server_events.anniversary_helper runtime API

- Module: gui.server_events.anniversary_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:43:45Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.server_events.anniversary_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ANNIVERSARY_EVENT_PREFIX", 
    "getEventNameByQuest"
  ]
}

### gui.server_events.anniversary_helper.ANNIVERSARY_EVENT_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.anniversary_helper.getEventNameByQuest

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/anniversary_helper.py", 
    "first_line": 4, 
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

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:43:45Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 0 relationships.
