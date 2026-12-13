# gui.battle_control.gui_vehicle_builder runtime API

- Module: gui.battle_control.gui_vehicle_builder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:17Z
- Symbols: 79
- Resources: 0

## Runtime symbols

### gui.battle_control.gui_vehicle_builder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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
  "attribute_count": 29, 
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
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.IGuiItemsFactory"
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__getUnpackedPostProgressionActionCDs

- Kind: method
- Signature: (self, packedCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__setExtData

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__setInvData

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder._VehicleBuilder__updateInvData

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.getResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setAmmunitionSetups

- Kind: method
- Signature: (self, vehSetups, setupIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setCrew

- Kind: method
- Signature: (self, crewCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setModifiers

- Kind: method
- Signature: (self, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setPostProgressionState

- Kind: method
- Signature: (self, vehPostProgression, disabledSwitchGroupIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setRoleSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setShells

- Kind: method
- Signature: (self, strCD, vehSetups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

### gui.battle_control.gui_vehicle_builder.VehicleBuilder.setStrCD

- Kind: method
- Signature: (self, strCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleBuilder"
}

### gui.battle_control.gui_vehicle_builder.VehicleState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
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
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState._VehicleState__getDefaultFeaturesState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState._VehicleState__getDefaultPairsState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState._VehicleState__getDefaultUnlocksState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState.addDisabledSwitch

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState.addFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState.addUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState.clean

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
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
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState.getPair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState.hasFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState.isResearchedTree

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState.isSwitchDisabled

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState.isUnlocked

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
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
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState.removeFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState.removePair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState.removeUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState.setPair

- Kind: method
- Signature: (self, stepID, pairTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState.toActionCDs

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState.toBattleActionCDsPack

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState.toRawData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
}

### gui.battle_control.gui_vehicle_builder.VehicleState.toggleSwitchLayout

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.gui_vehicle_builder.VehicleState"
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
  "callable": true
}

### gui.battle_control.gui_vehicle_builder.setDisabledSwitches

- Kind: function
- Signature: (state, groupIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.gui_vehicle_builder.setFeatures

- Kind: function
- Signature: (state, actionCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.gui_vehicle_builder.unpackActionCDs

- Kind: function
- Signature: (actionCDs, vppCache, treeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.gui_vehicle_builder.updateInvInstalled

- Kind: function
- Signature: (invData, setupsIndexes)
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

- 2026-12-12T22:43:17Z | runtime_introspection | Read-only REPL inventory: 79 symbols and 72 relationships.
