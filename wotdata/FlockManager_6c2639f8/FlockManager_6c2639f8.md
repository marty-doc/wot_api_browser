# FlockManager runtime API

- Module: FlockManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:29Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### FlockManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "FlockManager", 
    "Math", 
    "_FLOCK_ENABLED", 
    "absolute_import", 
    "g_FlockManager", 
    "getManager"
  ]
}

### FlockManager.FlockManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_FlockManager__onTrigger", 
    "_FlockManager__onVehicleEnter", 
    "_FlockManager__onVehicleLeave", 
    "addFlock", 
    "onProjectile", 
    "onSpaceLoaded", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### FlockManager.FlockManager._FlockManager__onTrigger

- Kind: method
- Signature: (self, flockId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockManager.FlockManager"
}

### FlockManager.FlockManager._FlockManager__onVehicleEnter

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockManager.FlockManager"
}

### FlockManager.FlockManager._FlockManager__onVehicleLeave

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockManager.FlockManager"
}

### FlockManager.FlockManager.addFlock

- Kind: method
- Signature: (self, position, radius, explosionRadius, respawnTime, flock)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockManager.FlockManager"
}

### FlockManager.FlockManager.onProjectile

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockManager.FlockManager"
}

### FlockManager.FlockManager.onSpaceLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockManager.FlockManager"
}

### FlockManager.FlockManager.start

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockManager.FlockManager"
}

### FlockManager.FlockManager.stop

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlockManager.FlockManager"
}

### FlockManager._FLOCK_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### FlockManager.g_FlockManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_FlockManager__flocks", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_FlockManager__flockManager", 
      "type": "BigWorld.WGFlockManager"
    }
  ], 
  "class": "FlockManager.FlockManager"
}

### FlockManager.getManager

- Kind: function
- Signature: ()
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

- FlockManager.FlockManager — DECLARES_METHOD → FlockManager.FlockManager._FlockManager__onTrigger (Runtime class dictionary)
- FlockManager.FlockManager — DECLARES_METHOD → FlockManager.FlockManager._FlockManager__onVehicleEnter (Runtime class dictionary)
- FlockManager.FlockManager — DECLARES_METHOD → FlockManager.FlockManager._FlockManager__onVehicleLeave (Runtime class dictionary)
- FlockManager.FlockManager — DECLARES_METHOD → FlockManager.FlockManager.addFlock (Runtime class dictionary)
- FlockManager.FlockManager — DECLARES_METHOD → FlockManager.FlockManager.onProjectile (Runtime class dictionary)
- FlockManager.FlockManager — DECLARES_METHOD → FlockManager.FlockManager.onSpaceLoaded (Runtime class dictionary)
- FlockManager.FlockManager — DECLARES_METHOD → FlockManager.FlockManager.start (Runtime class dictionary)
- FlockManager.FlockManager — DECLARES_METHOD → FlockManager.FlockManager.stop (Runtime class dictionary)
- FlockManager.FlockManager — INHERITS → __builtin__.object (Runtime class __bases__)
- FlockManager — EXPOSES_RUNTIME_INSTANCE → FlockManager.FlockManager (Instance found in module global namespace)
- FlockManager — IMPORTS → BigWorld (Runtime module namespace reference)
- FlockManager — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:29Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 12 relationships.
