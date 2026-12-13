# grinch.gui.prb_control.entities.pre_queue.permissions runtime API

- Module: grinch.gui.prb_control.entities.pre_queue.permissions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:08Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### grinch.gui.prb_control.entities.pre_queue.permissions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "GrinchPermissions", 
    "IGrinchController", 
    "PreQueuePermissions", 
    "absolute_import", 
    "dependency"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.permissions.GrinchPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "canCreateSquad", 
    "grinchCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.permissions.GrinchPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.GrinchPermissions"
}

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.getSquadConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.isEventPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.prbHintManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.selectMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

### grinch.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.permissions.IPrbPermissions"
  ]
}

### grinch.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions"
}

### grinch.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.prb_control.entities.pre_queue.permissions.GrinchPermissions — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.permissions.GrinchPermissions.canCreateSquad (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.GrinchPermissions — INHERITS → gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController — DECLARES_PROPERTY → grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canChangeVehicle (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions — DECLARES_METHOD → grinch.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canCreateSquad (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions — INHERITS → gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.permissions — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:08Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 18 relationships.
