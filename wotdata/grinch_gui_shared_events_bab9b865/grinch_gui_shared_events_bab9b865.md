# grinch.gui.shared.events runtime API

- Module: grinch.gui.shared.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:45Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### grinch.gui.shared.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AbilityEvent", 
    "BotOwnershipEvent", 
    "CapturablePointEvent", 
    "HomebaseMarkerEvent", 
    "RageAbilityEvent", 
    "SharedEvent", 
    "StackableEquipmentUpdateEvent", 
    "TurretDeployEvent", 
    "absolute_import"
  ]
}

### grinch.gui.shared.events.AbilityEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DART_STUN_MARK", 
    "SONAR_MARK"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.gui.shared.events.BotOwnershipEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "OWNERSHIP_STATE_CHANGED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.gui.shared.events.CapturablePointEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CAPTURABLE_POINT_UPDATE", 
    "INIT_CAPTURABLE_POINT", 
    "UPDATE_REQUEST"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.gui.shared.events.HomebaseMarkerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "HOMEBASE_MARKER_UPDATE"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.gui.shared.events.RageAbilityEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "VEHICLE_STATUS_CHANGED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.gui.shared.events.SharedEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.shared.events.StackableEquipmentUpdateEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "STACKABLE_EQUIPMENT_UPDATED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.gui.shared.events.TurretDeployEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "TURRET_DEPLOY_TIME_CHANGED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.shared.events.AbilityEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.shared.events.BotOwnershipEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.shared.events.CapturablePointEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.shared.events.HomebaseMarkerEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.shared.events.RageAbilityEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.shared.events.SharedEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.shared.events.StackableEquipmentUpdateEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.shared.events.TurretDeployEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:14Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
