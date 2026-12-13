# AttackBomber runtime API

- Module: AttackBomber
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:13Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### AttackBomber

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AreaOfEffect", 
    "AttackBomber", 
    "BigWorld", 
    "Math", 
    "SERVER_TICK_LENGTH", 
    "absolute_import", 
    "division", 
    "math", 
    "vehicles"
  ]
}

### AttackBomber.AreaOfEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "MAX_LAG", 
    "_AreaOfEffect__destroyAreaGO", 
    "_AreaOfEffect__onAreaGOLoaded", 
    "_AreaOfEffect__onSettingsChanged", 
    "_AreaOfEffect__settingsCore", 
    "_adjustedDelay", 
    "_areaDestroy", 
    "_direction", 
    "_isAreaVisible", 
    "_isAttackerEnemy", 
    "_isMarkersManagerReady", 
    "_onMarkersCreated", 
    "_showArea", 
    "_showMarker", 
    "areaColor", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "sessionProvider"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "AreaOfEffect.EffectRunner"
  ]
}

### AttackBomber.AreaOfEffect._AreaOfEffect__destroyAreaGO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackBomber.AreaOfEffect"
}

### AttackBomber.AreaOfEffect._AreaOfEffect__onAreaGOLoaded

- Kind: method
- Signature: (self, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackBomber.AreaOfEffect"
}

### AttackBomber.AreaOfEffect._AreaOfEffect__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackBomber.AreaOfEffect"
}

### AttackBomber.AreaOfEffect._adjustedDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackBomber.AreaOfEffect"
}

### AttackBomber.AreaOfEffect._areaDestroy

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackBomber.AreaOfEffect"
}

### AttackBomber.AreaOfEffect._direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackBomber.AreaOfEffect"
}

### AttackBomber.AreaOfEffect._isAreaVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackBomber.AreaOfEffect"
}

### AttackBomber.AreaOfEffect._isAttackerEnemy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackBomber.AreaOfEffect"
}

### AttackBomber.AreaOfEffect._isMarkersManagerReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackBomber.AreaOfEffect"
}

### AttackBomber.AreaOfEffect._onMarkersCreated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackBomber.AreaOfEffect"
}

### AttackBomber.AreaOfEffect._showArea

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackBomber.AreaOfEffect"
}

### AttackBomber.AreaOfEffect._showMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackBomber.AreaOfEffect"
}

### AttackBomber.AreaOfEffect.areaColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackBomber.AreaOfEffect"
}

### AttackBomber.AreaOfEffect.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackBomber.AreaOfEffect"
}

### AttackBomber.AreaOfEffect.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackBomber.AreaOfEffect"
}

### AttackBomber.AttackBomber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LINE_WIDTH", 
    "SKIP_FLAGS", 
    "STRIKE_LINES", 
    "_carpetBombing", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "AreaOfEffect.AreaOfEffect"
  ]
}

### AttackBomber.AttackBomber._carpetBombing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackBomber.AttackBomber"
}

### AttackBomber.AttackBomber.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackBomber.AttackBomber"
}

### AttackBomber.AttackBomber.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackBomber.AttackBomber"
}

### AttackBomber.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AttackBomber.AreaOfEffect — DECLARES_METHOD → AttackBomber.AreaOfEffect._AreaOfEffect__destroyAreaGO (Runtime class dictionary)
- AttackBomber.AreaOfEffect — DECLARES_METHOD → AttackBomber.AreaOfEffect._AreaOfEffect__onAreaGOLoaded (Runtime class dictionary)
- AttackBomber.AreaOfEffect — DECLARES_METHOD → AttackBomber.AreaOfEffect._AreaOfEffect__onSettingsChanged (Runtime class dictionary)
- AttackBomber.AreaOfEffect — DECLARES_METHOD → AttackBomber.AreaOfEffect._areaDestroy (Runtime class dictionary)
- AttackBomber.AreaOfEffect — DECLARES_METHOD → AttackBomber.AreaOfEffect._isAreaVisible (Runtime class dictionary)
- AttackBomber.AreaOfEffect — DECLARES_METHOD → AttackBomber.AreaOfEffect._isAttackerEnemy (Runtime class dictionary)
- AttackBomber.AreaOfEffect — DECLARES_METHOD → AttackBomber.AreaOfEffect._onMarkersCreated (Runtime class dictionary)
- AttackBomber.AreaOfEffect — DECLARES_METHOD → AttackBomber.AreaOfEffect._showArea (Runtime class dictionary)
- AttackBomber.AreaOfEffect — DECLARES_METHOD → AttackBomber.AreaOfEffect._showMarker (Runtime class dictionary)
- AttackBomber.AreaOfEffect — DECLARES_METHOD → AttackBomber.AreaOfEffect.onEnterWorld (Runtime class dictionary)
- AttackBomber.AreaOfEffect — DECLARES_METHOD → AttackBomber.AreaOfEffect.onLeaveWorld (Runtime class dictionary)
- AttackBomber.AreaOfEffect — DECLARES_PROPERTY → AttackBomber.AreaOfEffect._adjustedDelay (Runtime property descriptor)
- AttackBomber.AreaOfEffect — DECLARES_PROPERTY → AttackBomber.AreaOfEffect._direction (Runtime property descriptor)
- AttackBomber.AreaOfEffect — DECLARES_PROPERTY → AttackBomber.AreaOfEffect._isMarkersManagerReady (Runtime property descriptor)
- AttackBomber.AreaOfEffect — DECLARES_PROPERTY → AttackBomber.AreaOfEffect.areaColor (Runtime property descriptor)
- AttackBomber.AreaOfEffect — INHERITS → AreaOfEffect.EffectRunner (Runtime class __bases__)
- AttackBomber.AreaOfEffect — INHERITS → BigWorld.Entity (Runtime class __bases__)
- AttackBomber.AttackBomber — DECLARES_METHOD → AttackBomber.AttackBomber._carpetBombing (Runtime class dictionary)
- AttackBomber.AttackBomber — DECLARES_METHOD → AttackBomber.AttackBomber.onEnterWorld (Runtime class dictionary)
- AttackBomber.AttackBomber — DECLARES_METHOD → AttackBomber.AttackBomber.onLeaveWorld (Runtime class dictionary)
- AttackBomber.AttackBomber — INHERITS → AreaOfEffect.AreaOfEffect (Runtime class __bases__)
- AttackBomber — IMPORTS → BigWorld (Runtime module namespace reference)
- AttackBomber — IMPORTS → Math (Runtime module namespace reference)
- AttackBomber — IMPORTS → items.vehicles (Runtime module namespace reference)
- AttackBomber — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:32Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 25 relationships.
