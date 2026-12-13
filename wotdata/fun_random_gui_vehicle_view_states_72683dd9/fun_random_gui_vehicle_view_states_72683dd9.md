# fun_random.gui.vehicle_view_states runtime API

- Module: fun_random.gui.vehicle_view_states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:33Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### fun_random.gui.vehicle_view_states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "FunRandomVehicleViewState", 
    "FunSubModesWatcher", 
    "SelectedViewState", 
    "absolute_import", 
    "hasDesiredSubMode"
  ]
}

### fun_random.gui.vehicle_view_states.FunRandomVehicleViewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_FunRandomVehicleViewState__resolveStateByCurrentSubMode", 
    "_resolveVehicleState", 
    "isSuitableVehicle", 
    "setCustomizationVisible", 
    "setEliteShown", 
    "setLevelShown", 
    "setMaintenanceVisible", 
    "setRoleShown"
  ], 
  "bases": [
    "gui.vehicle_view_states.SelectedViewState", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.vehicle_view_states.FunRandomVehicleViewState._FunRandomVehicleViewState__resolveStateByCurrentSubMode

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunRandomVehicleViewState"
}

### fun_random.gui.vehicle_view_states.FunRandomVehicleViewState._resolveVehicleState

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunRandomVehicleViewState"
}

### fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.isSuitableVehicle

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunRandomVehicleViewState"
}

### fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.setCustomizationVisible

- Kind: method
- Signature: (self, customizationVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunRandomVehicleViewState"
}

### fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.setEliteShown

- Kind: method
- Signature: (self, eliteShown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunRandomVehicleViewState"
}

### fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.setLevelShown

- Kind: method
- Signature: (self, levelShown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunRandomVehicleViewState"
}

### fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.setMaintenanceVisible

- Kind: method
- Signature: (self, maintenanceVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunRandomVehicleViewState"
}

### fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.setRoleShown

- Kind: method
- Signature: (self, roleShown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunRandomVehicleViewState"
}

### fun_random.gui.vehicle_view_states.FunSubModesWatcher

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

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

### fun_random.gui.vehicle_view_states.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.FunSubModesWatcher"
}

### fun_random.gui.vehicle_view_states.SelectedViewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_isBroken", 
    "_isCustomizationEnabled", 
    "_isCustomizationVisible", 
    "_isDisabledInRent", 
    "_isEasyTankEquipEnabled", 
    "_isEasyTankEquipVisible", 
    "_isEliteShown", 
    "_isInHangar", 
    "_isLevelShown", 
    "_isMaintenanceVisible", 
    "_isOnlyForEventBattles", 
    "_isOutfitLocked", 
    "_isRoleShown", 
    "_locked", 
    "_resolvePrbState", 
    "_resolveVehicleState", 
    "getCustomizationTooltip", 
    "isCrewOpsEnabled", 
    "isCustomizationEnabled", 
    "isCustomizationVisible", 
    "isEasyTankEquipEnabled", 
    "isEasyTankEquipVisible", 
    "isEliteShown", 
    "isLevelShown", 
    "isLocked", 
    "isMaintenanceEnabled", 
    "isMaintenanceVisible", 
    "isOnlyForEventBattles", 
    "isOptionalDevicesOpsEnabled", 
    "isOutfitLocked", 
    "isRoleShown", 
    "isSuitableVehicle", 
    "isUIShown", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.vehicle_view_states.IVehicleViewState"
  ]
}

### fun_random.gui.vehicle_view_states.SelectedViewState._resolvePrbState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

### fun_random.gui.vehicle_view_states.SelectedViewState._resolveVehicleState

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

### fun_random.gui.vehicle_view_states.SelectedViewState.getCustomizationTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

### fun_random.gui.vehicle_view_states.SelectedViewState.isCrewOpsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

### fun_random.gui.vehicle_view_states.SelectedViewState.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

### fun_random.gui.vehicle_view_states.SelectedViewState.isCustomizationVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

### fun_random.gui.vehicle_view_states.SelectedViewState.isEasyTankEquipEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

### fun_random.gui.vehicle_view_states.SelectedViewState.isEasyTankEquipVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

### fun_random.gui.vehicle_view_states.SelectedViewState.isEliteShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

### fun_random.gui.vehicle_view_states.SelectedViewState.isLevelShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

### fun_random.gui.vehicle_view_states.SelectedViewState.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

### fun_random.gui.vehicle_view_states.SelectedViewState.isMaintenanceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

### fun_random.gui.vehicle_view_states.SelectedViewState.isMaintenanceVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

### fun_random.gui.vehicle_view_states.SelectedViewState.isOnlyForEventBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

### fun_random.gui.vehicle_view_states.SelectedViewState.isOptionalDevicesOpsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

### fun_random.gui.vehicle_view_states.SelectedViewState.isOutfitLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

### fun_random.gui.vehicle_view_states.SelectedViewState.isRoleShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

### fun_random.gui.vehicle_view_states.SelectedViewState.isSuitableVehicle

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

### fun_random.gui.vehicle_view_states.SelectedViewState.isUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

### fun_random.gui.vehicle_view_states.SelectedViewState.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.vehicle_view_states.SelectedViewState"
}

### fun_random.gui.vehicle_view_states.hasDesiredSubMode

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

- fun_random.gui.vehicle_view_states.FunRandomVehicleViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunRandomVehicleViewState._FunRandomVehicleViewState__resolveStateByCurrentSubMode (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunRandomVehicleViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunRandomVehicleViewState._resolveVehicleState (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunRandomVehicleViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.isSuitableVehicle (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunRandomVehicleViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.setCustomizationVisible (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunRandomVehicleViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.setEliteShown (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunRandomVehicleViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.setLevelShown (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunRandomVehicleViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.setMaintenanceVisible (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunRandomVehicleViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunRandomVehicleViewState.setRoleShown (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunRandomVehicleViewState — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.vehicle_view_states.FunRandomVehicleViewState — INHERITS → gui.vehicle_view_states.SelectedViewState (Runtime class __bases__)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.vehicle_view_states.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.vehicle_view_states.SelectedViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.SelectedViewState._resolvePrbState (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.SelectedViewState._resolveVehicleState (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.SelectedViewState.getCustomizationTooltip (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.SelectedViewState.isCrewOpsEnabled (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.SelectedViewState.isCustomizationEnabled (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.SelectedViewState.isCustomizationVisible (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.SelectedViewState.isEasyTankEquipEnabled (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.SelectedViewState.isEasyTankEquipVisible (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.SelectedViewState.isEliteShown (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.SelectedViewState.isLevelShown (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.SelectedViewState.isLocked (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.SelectedViewState.isMaintenanceEnabled (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.SelectedViewState.isMaintenanceVisible (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.SelectedViewState.isOnlyForEventBattles (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.SelectedViewState.isOptionalDevicesOpsEnabled (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.SelectedViewState.isOutfitLocked (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.SelectedViewState.isRoleShown (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.SelectedViewState.isSuitableVehicle (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState — DECLARES_METHOD → fun_random.gui.vehicle_view_states.SelectedViewState.isUIShown (Runtime class dictionary)
- fun_random.gui.vehicle_view_states.SelectedViewState — DECLARES_PROPERTY → fun_random.gui.vehicle_view_states.SelectedViewState.prbDispatcher (Runtime property descriptor)
- fun_random.gui.vehicle_view_states.SelectedViewState — INHERITS → gui.vehicle_view_states.IVehicleViewState (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:33Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 47 relationships.
