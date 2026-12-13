# last_stand.gui.impl.lobby.tank_setup.interactor runtime API

- Module: last_stand.gui.impl.lobby.tank_setup.interactor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:17Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.tank_setup.interactor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ActionTypes", 
    "ActionsFactory", 
    "BaseAutoRenewal", 
    "BigWorld", 
    "ConsumableInteractor", 
    "LSConsumableAutoRenewal", 
    "LSConsumableInteractor", 
    "LSTankSetupConstants", 
    "LSVehicleAutoEquipProcessor", 
    "Processor", 
    "absolute_import", 
    "adisp_process", 
    "decorators", 
    "getLSConsumables"
  ]
}

### last_stand.gui.impl.lobby.tank_setup.interactor.ActionTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BUY_AND_INSTALL_LS_CONSUMABLES_ACTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal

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

### last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.changeValue

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.getLocalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.processVehicleAutoRenewal

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.setLocalValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ConsumableInteractor__installedIndices", 
    "_createAutoRenewal", 
    "applyQuit", 
    "buyMore", 
    "confirm", 
    "getVehicleAfterInstall", 
    "revert", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor"
  ]
}

### last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor._createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.applyQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.buyMore

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.getVehicleAfterInstall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.updateFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableAutoRenewal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getValue", 
    "processVehicleAutoRenewal"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal"
  ]
}

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableAutoRenewal.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableAutoRenewal"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableAutoRenewal.processVehicleAutoRenewal

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableAutoRenewal"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CONFIRM_ACTION", 
    "_createAutoRenewal", 
    "confirm", 
    "getCurrentLayout", 
    "getInstalledLayout", 
    "getName", 
    "getVehicleAfterInstall", 
    "revert", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor"
  ]
}

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor._createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.getCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.getInstalledLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.getVehicleAfterInstall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.updateFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.LSTankSetupConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_CONSUMABLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.tank_setup.interactor.LSVehicleAutoEquipProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### last_stand.gui.impl.lobby.tank_setup.interactor.LSVehicleAutoEquipProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.LSVehicleAutoEquipProcessor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.interactor.Processor"
}

### last_stand.gui.impl.lobby.tank_setup.interactor.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.impl.lobby.tank_setup.interactor.getLSConsumables

- Kind: function
- Signature: (vehicle)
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

- last_stand.gui.impl.lobby.tank_setup.interactor.ActionTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.changeValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.getLocalValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.getValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.setLocalValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal.updateVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.BaseAutoRenewal — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor._createAutoRenewal (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.applyQuit (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.buyMore (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.confirm (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.getVehicleAfterInstall (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.revert (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor.updateFrom (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.ConsumableInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableAutoRenewal — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableAutoRenewal.getValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableAutoRenewal — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableAutoRenewal — INHERITS → gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor._createAutoRenewal (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.confirm (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.getCurrentLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.getInstalledLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.getName (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.getVehicleAfterInstall (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.revert (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor.updateFrom (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSConsumableInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSTankSetupConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSVehicleAutoEquipProcessor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.LSVehicleAutoEquipProcessor._request (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.LSVehicleAutoEquipProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.Processor._Processor__confirm (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.Processor._Processor__validate (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.Processor._errorHandler (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.Processor._getResCodeHandler (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.Processor._lockedVehicleHandler (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.Processor._request (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.Processor._response (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.Processor._successHandler (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.Processor.addPlugin (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.Processor.addPlugins (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.Processor.getPluginsByType (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.interactor.Processor.request (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.interactor.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.interactor — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.impl.lobby.tank_setup.interactor — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- last_stand.gui.impl.lobby.tank_setup.interactor — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:17Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 47 relationships.
