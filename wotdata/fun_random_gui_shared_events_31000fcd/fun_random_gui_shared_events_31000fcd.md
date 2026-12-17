# fun_random.gui.shared.events runtime API

- Module: fun_random.gui.shared.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:19Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### fun_random.gui.shared.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "EventBridge", 
    "FunEventScope", 
    "FunEventType", 
    "FunSelectionEvent", 
    "FunSubModesEvent", 
    "HasCtxEvent", 
    "IntEnum", 
    "SharedEvent", 
    "absolute_import", 
    "g_eventBus", 
    "unique"
  ]
}

### fun_random.gui.shared.events.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.shared.events.EventBridge

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_EventBridge__event", 
    "_EventBridge__scope"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.shared.events.FunEventScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT", 
    "DESIRABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### fun_random.gui.shared.events.FunEventType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "PROGRESSION_TICK", 
    "PROGRESSION_UPDATE", 
    "SUB_SELECTION", 
    "SUB_SETTINGS", 
    "SUB_STATUS_TICK", 
    "SUB_STATUS_UPDATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### fun_random.gui.shared.events.FunSelectionEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### fun_random.gui.shared.events.FunSubModesEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### fun_random.gui.shared.events.HasCtxEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### fun_random.gui.shared.events.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### fun_random.gui.shared.events.SharedEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.shared.events.unique

- Kind: function
- Signature: (enumeration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enumeration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 825, 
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

- fun_random.gui.shared.events.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.shared.events.EventBridge — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.shared.events.FunEventScope — INHERITS → enum.IntEnum (Runtime class __bases__)
- fun_random.gui.shared.events.FunEventType — INHERITS → enum.IntEnum (Runtime class __bases__)
- fun_random.gui.shared.events.FunSelectionEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- fun_random.gui.shared.events.FunSubModesEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- fun_random.gui.shared.events.HasCtxEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- fun_random.gui.shared.events.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- fun_random.gui.shared.events.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- fun_random.gui.shared.events.SharedEvent — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:19Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
