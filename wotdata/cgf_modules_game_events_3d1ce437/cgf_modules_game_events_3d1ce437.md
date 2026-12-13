# cgf_modules.game_events runtime API

- Module: cgf_modules.game_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:31Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### cgf_modules.game_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AddDamageStickerEvent", 
    "ArmorHitPlacement", 
    "EntityHitEvent", 
    "GunShellInfo", 
    "REGULAR", 
    "RemoveDamageStickerEvent", 
    "SceneHitEvent", 
    "VehicleHitEvent", 
    "VehicleShotEvent", 
    "WHEEL"
  ]
}

### cgf_modules.game_events.AddDamageStickerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### cgf_modules.game_events.ArmorHitPlacement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  WHEEL

  REGULAR

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "REGULAR", 
    "WHEEL", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### cgf_modules.game_events.ArmorHitPlacement.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_modules.game_events.ArmorHitPlacement"
}

### cgf_modules.game_events.EntityHitEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IEvent"
  ]
}

### cgf_modules.game_events.GunShellInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### cgf_modules.game_events.REGULAR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### cgf_modules.game_events.RemoveDamageStickerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IEvent"
  ]
}

### cgf_modules.game_events.SceneHitEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IEvent"
  ]
}

### cgf_modules.game_events.VehicleHitEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IEvent"
  ]
}

### cgf_modules.game_events.VehicleShotEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IEvent"
  ]
}

### cgf_modules.game_events.WHEEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_modules.game_events.AddDamageStickerEvent — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- cgf_modules.game_events.ArmorHitPlacement — DECLARES_PROPERTY → cgf_modules.game_events.ArmorHitPlacement.name (Runtime property descriptor)
- cgf_modules.game_events.ArmorHitPlacement — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- cgf_modules.game_events.EntityHitEvent — INHERITS → CGF.IEvent (Runtime class __bases__)
- cgf_modules.game_events.GunShellInfo — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- cgf_modules.game_events.RemoveDamageStickerEvent — INHERITS → CGF.IEvent (Runtime class __bases__)
- cgf_modules.game_events.SceneHitEvent — INHERITS → CGF.IEvent (Runtime class __bases__)
- cgf_modules.game_events.VehicleHitEvent — INHERITS → CGF.IEvent (Runtime class __bases__)
- cgf_modules.game_events.VehicleShotEvent — INHERITS → CGF.IEvent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:31Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 9 relationships.
