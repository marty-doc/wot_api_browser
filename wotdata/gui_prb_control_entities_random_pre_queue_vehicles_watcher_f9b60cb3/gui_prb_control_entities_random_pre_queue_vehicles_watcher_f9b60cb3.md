# gui.prb_control.entities.random.pre_queue.vehicles_watcher runtime API

- Module: gui.prb_control.entities.random.pre_queue.vehicles_watcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:56Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.random.pre_queue.vehicles_watcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BATTLE_MODE_VEH_TAGS_EXCEPT_REGULAR", 
    "BaseVehiclesWatcher", 
    "RegularVehiclesWatcher"
  ]
}

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_BaseVehiclesWatcher__compareVehStateByPriority", 
    "_BaseVehiclesWatcher__itemsCache", 
    "_BaseVehiclesWatcher__setCustomStates", 
    "_VEH_STATE_PRIORITIES", 
    "_clearCustomsStates", 
    "_getUnsuitableVehicles", 
    "_getUnsuitableVehiclesBase", 
    "_getVehiclesCustomStates", 
    "_update", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority

- Kind: method
- Signature: (self, oldState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._clearCustomsStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehiclesBase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getVehiclesCustomStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
}

### gui.prb_control.entities.random.pre_queue.vehicles_watcher.RegularVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority (Runtime class dictionary)
- gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates (Runtime class dictionary)
- gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._clearCustomsStates (Runtime class dictionary)
- gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehiclesBase (Runtime class dictionary)
- gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getVehiclesCustomStates (Runtime class dictionary)
- gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher._update (Runtime class dictionary)
- gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher.start (Runtime class dictionary)
- gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher.stop (Runtime class dictionary)
- gui.prb_control.entities.random.pre_queue.vehicles_watcher.BaseVehiclesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.random.pre_queue.vehicles_watcher.RegularVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:56Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
