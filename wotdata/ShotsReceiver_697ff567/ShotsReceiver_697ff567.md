# ShotsReceiver runtime API

- Module: ShotsReceiver
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:57Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### ShotsReceiver

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "EFFECT_MATERIAL_INDEXES_BY_IDS", 
    "EFFECT_MATERIAL_INDEXES_BY_NAMES", 
    "EffectOnShotComponent", 
    "Event", 
    "MaterialComponent", 
    "Math", 
    "ReplicableDynamicScriptComponent", 
    "ShotReceiverSystem", 
    "ShotsReceiver", 
    "SoundOnShotComponent", 
    "_DIR_UP", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "partial", 
    "registerReplicableComponent"
  ]
}

### ShotsReceiver.EffectOnShotComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "effectPath", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ShotsReceiver.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### ShotsReceiver.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShotsReceiver.Event"
}

### ShotsReceiver.MaterialComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "kind", 
    "materials"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ShotsReceiver.ReplicableDynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "cell", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.PyDynamicComponent"
  ]
}

### ShotsReceiver.ShotReceiverSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "EffectAccess", 
    "ExplosionAccess", 
    "MaterialAccess", 
    "Reactions", 
    "ShotActivated", 
    "ShotDeactivated", 
    "SoundAccess", 
    "_ShotReceiverSystem__onShot", 
    "_ShotReceiverSystem__processEffect", 
    "_ShotReceiverSystem__processExplosion", 
    "_ShotReceiverSystem__processSound", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### ShotsReceiver.ShotReceiverSystem._ShotReceiverSystem__onShot

- Kind: method
- Signature: (self, go, hitPoint, hitDir, speed, normal, shotID, effectIndex, prefabEffectIndex, shellType, shellCaliber, matKind, damagedDestructibles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShotsReceiver.ShotReceiverSystem"
}

### ShotsReceiver.ShotReceiverSystem._ShotReceiverSystem__processEffect

- Kind: method
- Signature: (self, gameObject, shot, effectPath, transform)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShotsReceiver.ShotReceiverSystem"
}

### ShotsReceiver.ShotReceiverSystem._ShotReceiverSystem__processExplosion

- Kind: method
- Signature: (self, gameObject, shot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShotsReceiver.ShotReceiverSystem"
}

### ShotsReceiver.ShotReceiverSystem._ShotReceiverSystem__processSound

- Kind: method
- Signature: (self, gameObject, shot, soundPath, transform)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShotsReceiver.ShotReceiverSystem"
}

### ShotsReceiver.ShotReceiverSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShotsReceiver.ShotReceiverSystem"
}

### ShotsReceiver.ShotsReceiver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "editorTitle", 
    "receiveShot"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### ShotsReceiver.ShotsReceiver.receiveShot

- Kind: method
- Signature: (self, hitPoint, hitDir, speed, normal, shotID, effectIndex, prefabEffectIndex, shellType, shellCaliber, matKind, damagedDestructibles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ShotsReceiver.ShotsReceiver"
}

### ShotsReceiver.SoundOnShotComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "soundPath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ShotsReceiver._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### ShotsReceiver.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ShotsReceiver.registerReplicableComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ShotsReceiver.EffectOnShotComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- ShotsReceiver.Event — DECLARES_METHOD → ShotsReceiver.Event.clear (Runtime class dictionary)
- ShotsReceiver.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- ShotsReceiver.MaterialComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- ShotsReceiver.ReplicableDynamicScriptComponent — INHERITS → __builtin__.PyDynamicComponent (Runtime class __bases__)
- ShotsReceiver.ShotReceiverSystem — DECLARES_METHOD → ShotsReceiver.ShotReceiverSystem._ShotReceiverSystem__onShot (Runtime class dictionary)
- ShotsReceiver.ShotReceiverSystem — DECLARES_METHOD → ShotsReceiver.ShotReceiverSystem._ShotReceiverSystem__processEffect (Runtime class dictionary)
- ShotsReceiver.ShotReceiverSystem — DECLARES_METHOD → ShotsReceiver.ShotReceiverSystem._ShotReceiverSystem__processExplosion (Runtime class dictionary)
- ShotsReceiver.ShotReceiverSystem — DECLARES_METHOD → ShotsReceiver.ShotReceiverSystem._ShotReceiverSystem__processSound (Runtime class dictionary)
- ShotsReceiver.ShotReceiverSystem — DECLARES_METHOD → ShotsReceiver.ShotReceiverSystem.update (Runtime class dictionary)
- ShotsReceiver.ShotReceiverSystem — INHERITS → CGF.System (Runtime class __bases__)
- ShotsReceiver.ShotsReceiver — DECLARES_METHOD → ShotsReceiver.ShotsReceiver.receiveShot (Runtime class dictionary)
- ShotsReceiver.ShotsReceiver — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ShotsReceiver.SoundOnShotComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- ShotsReceiver.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- ShotsReceiver — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- ShotsReceiver — IMPORTS → BigWorld (Runtime module namespace reference)
- ShotsReceiver — IMPORTS → CGF (Runtime module namespace reference)
- ShotsReceiver — IMPORTS → Math (Runtime module namespace reference)
- ShotsReceiver — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:57Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 20 relationships.
