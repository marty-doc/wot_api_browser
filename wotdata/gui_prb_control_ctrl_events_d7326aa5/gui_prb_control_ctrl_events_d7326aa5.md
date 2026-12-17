# gui.prb_control.ctrl_events runtime API

- Module: gui.prb_control.ctrl_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:41Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.prb_control.ctrl_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Event", 
    "_PrbCtrlEvents", 
    "g_prbCtrlEvents"
  ]
}

### gui.prb_control.ctrl_events._PrbCtrlEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_PrbCtrlEvents__eManager", 
    "clear", 
    "onLegacyInited", 
    "onLegacyIntroModeJoined", 
    "onLegacyIntroModeLeft", 
    "onPreQueueJoinFailure", 
    "onPreQueueJoined", 
    "onPreQueueLeft", 
    "onUnitBrowserModeLeft", 
    "onUnitCreationFailure", 
    "onUnitIntroModeJoined", 
    "onUnitIntroModeLeft", 
    "onVehicleClientStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.ctrl_events._PrbCtrlEvents.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.ctrl_events._PrbCtrlEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/ctrl_events.py", 
    "first_line": 58, 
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

- gui.prb_control.ctrl_events._PrbCtrlEvents — DECLARES_METHOD → gui.prb_control.ctrl_events._PrbCtrlEvents.clear (Runtime class dictionary)
- gui.prb_control.ctrl_events._PrbCtrlEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.ctrl_events — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:41Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.
