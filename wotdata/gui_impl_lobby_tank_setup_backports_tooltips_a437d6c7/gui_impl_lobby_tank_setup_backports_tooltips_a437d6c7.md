# gui.impl.lobby.tank_setup.backports.tooltips runtime API

- Module: gui.impl.lobby.tank_setup.backports.tooltips
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:30Z
- Symbols: 391
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.backports.tooltips

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BattleAbilitiesToolitpBuilder", 
    "BattleBoostersTooltipBuilder", 
    "ConsumableToolitpBuilder", 
    "HangarModuleTooltipBuilder", 
    "IItemsCache", 
    "ILoadoutController", 
    "OptDeviceTooltipBuilder", 
    "PANEL_SLOT_TOOLTIPS", 
    "ShellTooltipBuilder", 
    "TOOLTIPS", 
    "TOOLTIPS_CONSTANTS", 
    "TankSetupConstants", 
    "TankSetupFields", 
    "VehModuleTooltipBuilder", 
    "Vehicle", 
    "_PanelSlotTooltip", 
    "createTooltipData", 
    "dependency", 
    "getShellsPriceDiscountTooltipData", 
    "getSlotSpecTooltipData", 
    "getSlotTooltipData", 
    "namedtuple"
  ]
}

### gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getSlotItem", 
    "getEmptyTooltip", 
    "getInSlotTooltipData", 
    "getSpecialInfoSlotTooltip", 
    "getTooltipData", 
    "getVehicle", 
    "itemsCache"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder"
  ]
}

### gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder._getSlotItem

- Kind: method
- Signature: (cls, vehicle, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder.getEmptyTooltip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder.getInSlotTooltipData

- Kind: method
- Signature: (cls, vehicle, slotID, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "slotID", 
      "intCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder.getSpecialInfoSlotTooltip

- Kind: method
- Signature: (cls, vehicle, slotID, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "slotID", 
      "intCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder.getTooltipData

- Kind: method
- Signature: (cls, _, slotID, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "_", 
      "slotID", 
      "intCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder.getVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "currentSection"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattleBoostersTooltipBuilder__loadoutController", 
    "_getInSlotTooltipAlias", 
    "_getSlotItem", 
    "_getTooltipSpecialAlias", 
    "getEmptyTooltip", 
    "getVehicle", 
    "itemsCache"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder"
  ]
}

### gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder._getInSlotTooltipAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder._getSlotItem

- Kind: method
- Signature: (cls, vehicle, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder._getTooltipSpecialAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder.getEmptyTooltip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder.getVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "currentSection"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ConsumableToolitpBuilder__loadoutController", 
    "_getSlotItem", 
    "getEmptyTooltip", 
    "getVehicle"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder"
  ]
}

### gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder._getSlotItem

- Kind: method
- Signature: (cls, vehicle, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder.getEmptyTooltip

- Kind: method
- Signature: (cls, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder.getVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "currentSection"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getInSlotTooltipAlias", 
    "_getSlotItem", 
    "_getTooltipSpecialAlias", 
    "getEmptyTooltip", 
    "getInSlotTooltipData", 
    "getPanelSlotTooltip", 
    "getSpecialInfoSlotTooltip", 
    "getTooltipData", 
    "getVehicle", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder._getInSlotTooltipAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder._getSlotItem

- Kind: method
- Signature: (cls, vehicle, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder._getTooltipSpecialAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder.getEmptyTooltip

- Kind: method
- Signature: (cls, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder.getInSlotTooltipData

- Kind: method
- Signature: (cls, vehicle, slotID, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "slotID", 
      "intCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder.getPanelSlotTooltip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "slotID", 
      "intCD"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder.getSpecialInfoSlotTooltip

- Kind: method
- Signature: (cls, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder.getTooltipData

- Kind: method
- Signature: (cls, vehicle, slotID, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "slotID", 
      "intCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder.getVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "currentSection"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache"
}

### gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache"
}

### gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache"
}

### gui.impl.lobby.tank_setup.backports.tooltips.ILoadoutController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clearInteractor", 
    "interactor", 
    "onInteractorUpdated", 
    "onResetItem", 
    "onSlotSelected", 
    "onSpecializationSelect", 
    "onUpdateFromItem", 
    "setInteractor"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.tank_setup.backports.tooltips.ILoadoutController.clearInteractor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.ILoadoutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.ILoadoutController.interactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.ILoadoutController"
}

### gui.impl.lobby.tank_setup.backports.tooltips.ILoadoutController.setInteractor

- Kind: method
- Signature: (self, interactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.ILoadoutController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "interactor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OptDeviceTooltipBuilder__loadoutController", 
    "_getInSlotTooltipAlias", 
    "_getSlotItem", 
    "getEmptyTooltip", 
    "getVehicle"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder"
  ]
}

### gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder._getInSlotTooltipAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder._getSlotItem

- Kind: method
- Signature: (cls, vehicle, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder.getEmptyTooltip

- Kind: method
- Signature: (cls, vehicle, slotID, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "slotID", 
      "intCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder.getVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "currentSection"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ShellTooltipBuilder__loadoutController", 
    "_getInSlotTooltipAlias", 
    "_getSlotItem", 
    "_getTooltipSpecialAlias", 
    "getVehicle", 
    "itemsCache"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder"
  ]
}

### gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder._getInSlotTooltipAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder._getSlotItem

- Kind: method
- Signature: (cls, vehicle, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder._getTooltipSpecialAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder.getVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "currentSection"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4802, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.battleresults_efficiencyheader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.contact_status_inbattle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.crewRole

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "role"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.customizationDisabledItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "typeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.customizationItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "typeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_excel_addparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_excel_addparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_excel_objparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_excel_objparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_battles_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_param_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_param_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_rank

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_table_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_table_all_header

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_task_eventtype_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_task_eventtype_notfull

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_task_selection

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getAdvancedDescription

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getAdvancedHeaderShellType

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getAvgParameterCommentKey

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getAwardBody

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getAwardHeader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getHeaderBtnClickDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "btnType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getHeaderBtnDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "btnType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getHeaderBtnTitle

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "btnType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getItemBoxTooltip

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getNotRecruitedTankmanEventName

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getRentLeftTypeLabel

- Kind: method
- Signature: (cls, rentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "rentType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.roleForSkill

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "role"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.tank_params_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.template_all_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.vehicleparams_bonus_extra

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.vehiclepreview_buybutton_all

- Kind: method
- Signature: (cls, key0, part)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "part"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.impl.lobby.tank_setup.backports.tooltips.TankSetupConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.backports.tooltips.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TankSetupConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_constants.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.TankSetupFields

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AMMO_PANEL_SLOT", 
    "TANK_SETUP_CARD", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.backports.tooltips.TankSetupFields._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.TankSetupFields", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_fields.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.VehModuleTooltipBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder"
  ]
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips.Vehicle"
}

### gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_PanelSlotTooltip(tooltip, emptyTooltip)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "emptyTooltip", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _PanelSlotTooltip object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _PanelSlotTooltip object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip.emptyTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip"
}

### gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip"
}

### gui.impl.lobby.tank_setup.backports.tooltips.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "tooltip", 
      "isSpecial", 
      "specialAlias", 
      "specialArgs", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.getShellsPriceDiscountTooltipData

- Kind: function
- Signature: (event, tooltipId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "event", 
      "tooltipId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.getSlotSpecTooltipData

- Kind: function
- Signature: (event, tooltipId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "event", 
      "tooltipId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.getSlotTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "event", 
      "vehicle", 
      "currentSlotID", 
      "currentSection", 
      "tooltipsMap"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.tooltips.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder._getSlotItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder.getEmptyTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder.getInSlotTooltipData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder.getSpecialInfoSlotTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder.getVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleAbilitiesToolitpBuilder — INHERITS → gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder._getInSlotTooltipAlias (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder._getSlotItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder._getTooltipSpecialAlias (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder.getEmptyTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder.getVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.BattleBoostersTooltipBuilder — INHERITS → gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder._getSlotItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder.getEmptyTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder.getVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder — INHERITS → gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder._getInSlotTooltipAlias (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder._getSlotItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder._getTooltipSpecialAlias (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder.getEmptyTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder.getInSlotTooltipData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder.getPanelSlotTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder.getSpecialInfoSlotTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder.getVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.ILoadoutController — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.ILoadoutController.clearInteractor (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.ILoadoutController — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.ILoadoutController.setInteractor (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.ILoadoutController — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.ILoadoutController.interactor (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.ILoadoutController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder._getInSlotTooltipAlias (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder._getSlotItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder.getEmptyTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder.getVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.OptDeviceTooltipBuilder — INHERITS → gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder._getInSlotTooltipAlias (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder._getSlotItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder._getTooltipSpecialAlias (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder.getVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.ShellTooltipBuilder — INHERITS → gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.level (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.TankSetupConstants — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.TankSetupFields — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.TankSetupFields._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.TankSetupFields — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.VehModuleTooltipBuilder — INHERITS → gui.impl.lobby.tank_setup.backports.tooltips.HangarModuleTooltipBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._buildCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._compare (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._getDescriptor (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._getShortInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._mayPurchase (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._sortByType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.clearCustomState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.copyCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAnchors (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getCustomState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getMechanics (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getRentPackage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getShopIcon (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasLockMode (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasStyle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.initCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.installPostProgression (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isGroupReady (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.mayPurchase (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.mayRent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.mayRestore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.setCustomState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.setOutfits (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.battleAbilities (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.battleBoosters (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.bonuses (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.buyPrices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.canSell (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.canTradeIn (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.canTradeOff (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.chassis (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.clanLock (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.compactDescr (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.consumables (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.crew (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.crewIndices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.discountPercentage (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.engine (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.fuelTank (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.fullDescription (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.groupIDs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.gun (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasConsumables (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasCrew (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasShells (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.hasTurrets (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.health (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.icon (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.iconContour (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.iconSmall (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.iconUnique (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.invID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAlive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isBroken (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCollectible (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCrewFull (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isDisabled (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isElite (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isEvent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isExternalRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isFavorite (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isFullyElite (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isInBattle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isInUnit (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isModeHidden (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isObserver (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPremium (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isPurchased (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRentable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRented (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isScout (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isSecret (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isSelected (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isSpecial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTelecom (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isUnique (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isWotPlus (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.isXPToTman (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.lastCrew (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.level (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.lock (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.longUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.minRentDuration (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.minRentPrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.miscAttrs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.modelState (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.modules (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.name (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.optDevices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.outfits (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.postProgression (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.radio (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentCompensation (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentPackages (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.repairCost (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.restorePrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.role (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.roleActions (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.roleLabel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.searchableUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.settings (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.setupLayouts (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.shells (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.shortUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.tags (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.turret (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.type (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.typeDescr (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.typeUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.unlockedBy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.userName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips.Vehicle.xp (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip._asdict (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip._make (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip._replace (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip.emptyTooltip (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip.tooltip (Runtime property descriptor)
- gui.impl.lobby.tank_setup.backports.tooltips._PanelSlotTooltip — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.tooltips — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:30Z | runtime_introspection | Read-only REPL inventory: 391 symbols and 386 relationships.
