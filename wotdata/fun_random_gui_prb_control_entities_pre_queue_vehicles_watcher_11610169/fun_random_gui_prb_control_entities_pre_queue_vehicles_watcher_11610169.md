# fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher runtime API

- Module: fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:28Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLE_MODE_VEH_TAGS_EXCEPT_FUN", 
    "FunRandomVehiclesWatcher", 
    "FunSubModesWatcher", 
    "IItemsCache", 
    "LimitedLevelVehiclesWatcher", 
    "RestrictedVehiclesWatcher", 
    "absolute_import", 
    "chain", 
    "dependency", 
    "hasDesiredSubMode"
  ]
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_FunRandomVehiclesWatcher__itemsCache", 
    "_getAllowedVehicleTypes", 
    "_getForbiddenVehicleClasses", 
    "_getForbiddenVehicleTypes", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher", 
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher._getAllowedVehicleTypes

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher._getForbiddenVehicleClasses

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher._getForbiddenVehicleTypes

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher._getValidLevels

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_LimitedLevelVehiclesWatcher__itemsCache", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getValidLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_RestrictedVehiclesWatcher__itemsCache", 
    "_getAllowedVehicleTypes", 
    "_getForbiddenVehicleClasses", 
    "_getForbiddenVehicleTypes", 
    "_getUnsuitableVehicles", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getAllowedVehicleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleClasses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.hasDesiredSubMode

- Kind: function
- Signature: (defReturn=, abortAction=)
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

- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher._getForbiddenVehicleClasses (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher._getForbiddenVehicleTypes (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher._getValidLevels (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher.start (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher.stop (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunRandomVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.fini (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.init (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.onDisconnected (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.update (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.items (Runtime property descriptor)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.waitForSync (Runtime property descriptor)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getValidLevels (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher.stop (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleClasses (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleTypes (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher.stop (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.vehicles_watcher — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:28Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 46 relationships.
