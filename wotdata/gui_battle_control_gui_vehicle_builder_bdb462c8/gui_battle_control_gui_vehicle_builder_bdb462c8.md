# gui.battle_control.gui_vehicle_builder runtime API

- Module: gui.battle_control.gui_vehicle_builder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:49Z
- Symbols: 79
- Resources: 0

## Runtime symbols

### gui.battle_control.gui_vehicle_builder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "EXT_DATA_MODIFIERS_KEY", 
    "EXT_DATA_PROGRESSION_KEY", 
    "EXT_DATA_SLOT_KEY", 
    "IGuiItemsFactory", 
    "VehicleBuilder", 
    "VehicleState", 
    "absolute_import", 
    "dependency", 
    "getInstalledShells", 
    "setDisabledSwitches", 
    "setFeatures", 
    "unpackActionCDs", 
    "updateInvInstalled", 
    "vehicles"
  ]
}

### gui.battle_control.gui_vehicle_builder.EXT_DATA_MODIFIERS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.gui_vehicle_builder.EXT_DATA_PROGRESSION_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.gui_vehicle_builder.EXT_DATA_SLOT_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "playerDBID", 
      "rated7x7Seasons"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "descriptor", 
      "proxy", 
      "extraData", 
      "receivedBadges"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemTypeIdx"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "compactDecrs", 
      "proxy"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "lootBoxID", 
      "lootBoxConfig", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "itemType"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "count", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "vehicle", 
      "dismissedAt", 
      "proxy", 
      "vehicleSlotIdx", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "", 
      "", 
      "", 
      "-1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "tmanDescr", 
      "tankmanDossierDescr", 
      "extDossier", 
      "playerDBID", 
      "currentVehicleItem"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "state", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "typeCompDescr", 
      "proxy", 
      "extData", 
      "invData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "-1", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "vehTypeCompDescr", 
      "playerDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_VehicleBuilder__assertNotSet", 
    "_VehicleBuilder__getUnpackedPostProgressionActionCDs", 
    "_VehicleBuilder__itemsFactory", 
    "_VehicleBuilder__setExtData", 
    "_VehicleBuilder__setInvData", 
    "_VehicleBuilder__updateInvData", 
    "getResult", 
    "setAmmunitionSetups", 
    "setCrew", 
    "setModifiers", 
    "setPostProgressionState", 
    "setRoleSlot", 
    "setSettings", 
    "setShells", 
    "setStrCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__assertNotSet

- Kind: method
- Signature: (target, keys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "target", 
      "keys"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__getUnpackedPostProgressionActionCDs

- Kind: method
- Signature: (self, packedCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "packedCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__setExtData

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__setInvData

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__updateInvData

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.getResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setAmmunitionSetups

- Kind: method
- Signature: (self, vehSetups, setupIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehSetups", 
      "setupIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setCrew

- Kind: method
- Signature: (self, crewCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "crewCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setModifiers

- Kind: method
- Signature: (self, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modifiers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setPostProgressionState

- Kind: method
- Signature: (self, vehPostProgression, disabledSwitchGroupIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehPostProgression", 
      "disabledSwitchGroupIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setRoleSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setShells

- Kind: method
- Signature: (self, strCD, vehSetups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "strCD", 
      "vehSetups"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setStrCD

- Kind: method
- Signature: (self, strCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "strCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_VehicleState__getDefaultDisabledSwitchesState", 
    "_VehicleState__getDefaultFeaturesState", 
    "_VehicleState__getDefaultPairsState", 
    "_VehicleState__getDefaultUnlocksState", 
    "_disabledSwitches", 
    "_features", 
    "_pairs", 
    "_unlocks", 
    "addDisabledSwitch", 
    "addFeature", 
    "addUnlock", 
    "clean", 
    "disabledSwitches", 
    "features", 
    "getDefaultState", 
    "getPair", 
    "hasFeature", 
    "isEmpty", 
    "isResearchedTree", 
    "isSwitchDisabled", 
    "isUnlocked", 
    "pairs", 
    "removeDisabledSwitch", 
    "removeFeature", 
    "removePair", 
    "removeUnlock", 
    "setPair", 
    "toActionCDs", 
    "toBattleActionCDsPack", 
    "toRawData", 
    "toggleSwitchLayout", 
    "unlocks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.gui_vehicle_builder.VehicleState._VehicleState__getDefaultDisabledSwitchesState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState._VehicleState__getDefaultFeaturesState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState._VehicleState__getDefaultPairsState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState._VehicleState__getDefaultUnlocksState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState.addDisabledSwitch

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState.addFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState.addUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState.clean

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "removeUnlocks", 
      "removePairs", 
      "removeFeatures", 
      "removeDisabledSwitches"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState.disabledSwitches

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState.features

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState.getDefaultState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState.getPair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState.hasFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState.isResearchedTree

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState.isSwitchDisabled

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState.isUnlocked

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState.pairs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState.removeDisabledSwitch

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState.removeFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState.removePair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState.removeUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState.setPair

- Kind: method
- Signature: (self, stepID, pairTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stepID", 
      "pairTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState.toActionCDs

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState.toBattleActionCDsPack

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState.toRawData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState.toggleSwitchLayout

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.VehicleState.unlocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.getInstalledShells

- Kind: function
- Signature: (shellsCDs, shellsLayout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shellsCDs", 
      "shellsLayout"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/helpers.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.setDisabledSwitches

- Kind: function
- Signature: (state, groupIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "state", 
      "groupIDs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/helpers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.setFeatures

- Kind: function
- Signature: (state, actionCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "state", 
      "actionCDs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/helpers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.unpackActionCDs

- Kind: function
- Signature: (actionCDs, vppCache, treeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "actionCDs", 
      "vppCache", 
      "treeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.gui_vehicle_builder.updateInvInstalled

- Kind: function
- Signature: (invData, setupsIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "invData", 
      "setupsIndexes"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/helpers.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__assertNotSet (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__getUnpackedPostProgressionActionCDs (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__setExtData (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__setInvData (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__updateInvData (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleBuilder.getResult (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleBuilder.setAmmunitionSetups (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleBuilder.setCrew (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleBuilder.setModifiers (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleBuilder.setPostProgressionState (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleBuilder.setRoleSlot (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleBuilder.setSettings (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleBuilder.setShells (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleBuilder.setStrCD (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState._VehicleState__getDefaultDisabledSwitchesState (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState._VehicleState__getDefaultFeaturesState (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState._VehicleState__getDefaultPairsState (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState._VehicleState__getDefaultUnlocksState (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState.addDisabledSwitch (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState.addFeature (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState.addUnlock (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState.clean (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState.getDefaultState (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState.getPair (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState.hasFeature (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState.isEmpty (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState.isResearchedTree (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState.isSwitchDisabled (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState.isUnlocked (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState.removeDisabledSwitch (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState.removeFeature (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState.removePair (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState.removeUnlock (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState.setPair (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState.toActionCDs (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState.toBattleActionCDsPack (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState.toRawData (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_METHOD → gui.battle_control.gui_vehicle_builder.VehicleState.toggleSwitchLayout (Runtime class dictionary)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_PROPERTY → gui.battle_control.gui_vehicle_builder.VehicleState.disabledSwitches (Runtime property descriptor)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_PROPERTY → gui.battle_control.gui_vehicle_builder.VehicleState.features (Runtime property descriptor)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_PROPERTY → gui.battle_control.gui_vehicle_builder.VehicleState.pairs (Runtime property descriptor)
- gui.battle_control.gui_vehicle_builder.VehicleState — DECLARES_PROPERTY → gui.battle_control.gui_vehicle_builder.VehicleState.unlocks (Runtime property descriptor)
- gui.battle_control.gui_vehicle_builder.VehicleState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.gui_vehicle_builder — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.gui_vehicle_builder — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:49Z | runtime_introspection | Read-only REPL inventory: 79 symbols and 72 relationships.
