# gui.impl.lobby.tank_setup.interactors.base runtime API

- Module: gui.impl.lobby.tank_setup.interactors.base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:50Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.interactors.base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseAutoRenewal", 
    "BaseInteractor", 
    "Event", 
    "IItemsCache", 
    "InteractingItem", 
    "NONE_ID", 
    "decorators", 
    "dependency", 
    "typing"
  ]
}

### gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_value", 
    "_vehicle", 
    "changeValue", 
    "getLocalValue", 
    "getValue", 
    "processVehicleAutoRenewal", 
    "setLocalValue", 
    "updateVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.changeValue

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.getLocalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.processVehicleAutoRenewal

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.setLocalValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_BaseInteractor__autoRenewal", 
    "_BaseInteractor__createAutoRenewal", 
    "_createAutoRenewal", 
    "_item", 
    "_itemsCache", 
    "affectsTTC", 
    "applyAutoRenewal", 
    "applyQuit", 
    "clear", 
    "confirm", 
    "getAutoRenewal", 
    "getChangedList", 
    "getCurrentLayout", 
    "getInstalledLayout", 
    "getInteractingItem", 
    "getItem", 
    "getName", 
    "getPlayerLayout", 
    "getSetupLayout", 
    "getVehicleAfterInstall", 
    "hasChanged", 
    "hasItem", 
    "isPlayerLayout", 
    "itemUpdated", 
    "onAcceptComplete", 
    "onRevert", 
    "onSlotAction", 
    "revert", 
    "setItem", 
    "showExitConfirmDialog", 
    "updateFrom"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor._BaseInteractor__createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor._createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.affectsTTC

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.applyAutoRenewal

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.applyQuit

- Kind: method
- Signature: (self, callback, skipApplyAutoRenewal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.confirm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getChangedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getInstalledLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getInteractingItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getVehicleAfterInstall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.hasChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.hasItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.isPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.itemUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.onAcceptComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.onRevert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.onSlotAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.setItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.showExitConfirmDialog

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.updateFrom

- Kind: method
- Signature: (self, vehicle, onlyInstalled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
}

### gui.impl.lobby.tank_setup.interactors.base.IItemsCache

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

### gui.impl.lobby.tank_setup.interactors.base.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.IItemsCache"
}

### gui.impl.lobby.tank_setup.interactors.base.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.IItemsCache"
}

### gui.impl.lobby.tank_setup.interactors.base.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.IItemsCache"
}

### gui.impl.lobby.tank_setup.interactors.base.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.IItemsCache"
}

### gui.impl.lobby.tank_setup.interactors.base.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.IItemsCache"
}

### gui.impl.lobby.tank_setup.interactors.base.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.IItemsCache"
}

### gui.impl.lobby.tank_setup.interactors.base.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.IItemsCache"
}

### gui.impl.lobby.tank_setup.interactors.base.InteractingItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_InteractingItem__item", 
    "_itemsCache", 
    "clear", 
    "getItem", 
    "onAcceptComplete", 
    "onItemUpdated", 
    "onRevert", 
    "onSlotAction", 
    "setItem"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.interactors.base.InteractingItem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.InteractingItem"
}

### gui.impl.lobby.tank_setup.interactors.base.InteractingItem.getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.InteractingItem"
}

### gui.impl.lobby.tank_setup.interactors.base.InteractingItem.setItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base.InteractingItem"
}

### gui.impl.lobby.tank_setup.interactors.base.NONE_ID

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

- gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.changeValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.getLocalValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.setLocalValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor._BaseInteractor__createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.applyAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getChangedList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getInteractingItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.hasChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.isPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.itemUpdated (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.onAcceptComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.onRevert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.onSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.setItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor.hasItem (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.base.BaseInteractor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.base.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.base.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.base.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.base.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.base.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.interactors.base.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.base.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.base.InteractingItem — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.InteractingItem.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.InteractingItem — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.InteractingItem.getItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.InteractingItem — DECLARES_METHOD → gui.impl.lobby.tank_setup.interactors.base.InteractingItem.setItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base.InteractingItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.base — IMPORTS → Event (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.base — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.base — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.base — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:24:50Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 52 relationships.
