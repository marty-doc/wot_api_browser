# battle_royale.gui.shared.events runtime API

- Module: battle_royale.gui.shared.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:58Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### battle_royale.gui.shared.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AirDropEvent", 
    "DeathZoneEvent", 
    "HasCtxEvent", 
    "LootEvent", 
    "absolute_import"
  ]
}

### battle_royale.gui.shared.events.AirDropEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AIR_DROP_ENTERED", 
    "AIR_DROP_LANDED", 
    "AIR_DROP_LEFT", 
    "AIR_DROP_NXT_SPAWNED", 
    "AIR_DROP_SPAWNED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### battle_royale.gui.shared.events.DeathZoneEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "UPDATE_DEATH_ZONE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### battle_royale.gui.shared.events.HasCtxEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### battle_royale.gui.shared.events.LootEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LOOT_PICKED_UP"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.shared.events.AirDropEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- battle_royale.gui.shared.events.DeathZoneEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- battle_royale.gui.shared.events.HasCtxEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- battle_royale.gui.shared.events.LootEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:13Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
