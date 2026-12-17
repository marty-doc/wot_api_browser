# comp7.gui.prb_control.entities.squad.actions_validator runtime API

- Module: comp7.gui.prb_control.entities.squad.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:58Z
- Symbols: 160
- Resources: 0

## Runtime symbols

### comp7.gui.prb_control.entities.squad.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BATTLE_MODE_VEH_TAGS_EXCEPT_COMP7", 
    "BaseActionsValidator", 
    "CommanderValidator", 
    "Comp7SquadActionsValidator", 
    "IComp7Controller", 
    "IPlatoonController", 
    "IS_DEVELOPMENT", 
    "PrimeTimeStatus", 
    "SquadActionsValidator", 
    "SquadVehiclesValidator", 
    "UNIT_RESTRICTION", 
    "UnitPlayerValidator", 
    "UnitSlotsValidator", 
    "ValidationResult", 
    "_Comp7ModeStatusValidator", 
    "_Comp7PlayerValidator", 
    "_Comp7SlotValidator", 
    "_Comp7VehiclesValidator", 
    "_PrimeTimeValidator", 
    "_UnitSlotsValidator", 
    "absolute_import", 
    "dependency", 
    "typing", 
    "viewvalues"
  ]
}

### comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_validate", 
    "addValidator", 
    "addWarning", 
    "removeValidator", 
    "removeWarning"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "validator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "warning"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "validator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "warning"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

### comp7.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator.canPlayerDoAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ignoreEnable"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.CommanderValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_isEnabled"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator"
  ]
}

### comp7.gui.prb_control.entities.squad.actions_validator.CommanderValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.CommanderValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.Comp7SquadActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createPlayerValidator", 
    "_createSlotsValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
  ]
}

### comp7.gui.prb_control.entities.squad.actions_validator.Comp7SquadActionsValidator._createPlayerValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.Comp7SquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.Comp7SquadActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.Comp7SquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.Comp7SquadActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.Comp7SquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "retryTimes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller"
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startAutoSearchOnUnitJoin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hideOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toggleUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isExit", 
      "ignoreConfirmation", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "mapID", 
      "entity", 
      "currentVehicle", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "platoonTank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xPopoverOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skipAmmocheck", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### comp7.gui.prb_control.entities.squad.actions_validator.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createLevelsValidator", 
    "_createSlotsValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
  ]
}

### comp7.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createLevelsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_validator.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_validator.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_validator.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getVehiclesInfo"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator"
  ]
}

### comp7.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_validator.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.UNIT_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "BAN_IS_SET", 
    "COMMANDER_VEHICLE_NOT_SELECTED", 
    "CURFEW", 
    "FORT_DISABLED", 
    "HAS_FROZEN_VEHICLES", 
    "INVALID_TOTAL_LEVEL", 
    "IS_IN_ARENA", 
    "IS_IN_IDLE", 
    "IS_IN_PRE_ARENA", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MAX_TOTAL_LEVEL", 
    "MIN_SLOTS", 
    "MIN_TOTAL_LEVEL", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "NEED_PLAYERS_SEARCH", 
    "NOT_IN_SLOT", 
    "NOT_READY_IN_SLOTS", 
    "PLAY_LIMITS_IS_ACTIVE", 
    "RANK_RESTRICTION", 
    "ROTATION_GROUP_LOCKED", 
    "UNDEFINED", 
    "UNIT_INACTIVE_PERIPHERY_BATTLE", 
    "UNIT_INACTIVE_PERIPHERY_SORTIE", 
    "UNIT_INACTIVE_PERIPHERY_UNDEF", 
    "UNIT_IS_FULL", 
    "UNIT_IS_IN_PLAYERS_MATCHING", 
    "UNIT_IS_LOCKED", 
    "UNIT_MAINTENANCE", 
    "UNIT_MIN_CLAN_MEMBERS", 
    "UNIT_NOT_FULL", 
    "UNIT_WAITINGFORDATA", 
    "UNIT_WILL_SEARCH_PLAYERS", 
    "UNIT_WRONG_DATA", 
    "UNSUITABLE_VEHICLE", 
    "VEHICLES_GROUP_IS_FULL", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CREW_NOT_FULL", 
    "VEHICLE_INVALID_LEVEL", 
    "VEHICLE_IS_IN_BATTLE", 
    "VEHICLE_LIMITS", 
    "VEHICLE_NOT_SELECTED", 
    "VEHICLE_NOT_VALID", 
    "VEHICLE_NOT_VALID_FOR_EVENT", 
    "VEHICLE_RENT_IS_OVER", 
    "VEHICLE_WRONG_MODE", 
    "XP_PENALTY_VEHICLE_LEVELS", 
    "ZERO_TOTAL_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.prb_control.entities.squad.actions_validator.UnitPlayerValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### comp7.gui.prb_control.entities.squad.actions_validator.UnitPlayerValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.UnitPlayerValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.UnitSlotsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.CommanderValidator"
  ]
}

### comp7.gui.prb_control.entities.squad.actions_validator.UnitSlotsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.UnitSlotsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_validator.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ValidationResult(isValid, restriction, ctx)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult", 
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

### comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult", 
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

### comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult", 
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

### comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

### comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

### comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

### comp7.gui.prb_control.entities.squad.actions_validator._Comp7ModeStatusValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Comp7ModeStatusValidator__isModeOfflineForPlayer", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### comp7.gui.prb_control.entities.squad.actions_validator._Comp7ModeStatusValidator._Comp7ModeStatusValidator__isModeOfflineForPlayer

- Kind: method
- Signature: (pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator._Comp7ModeStatusValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator._Comp7ModeStatusValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator._Comp7ModeStatusValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator._Comp7PlayerValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7PlayerValidator__comp7Ctrl", 
    "_Comp7PlayerValidator__getPlayersRanks", 
    "_Comp7PlayerValidator__platoonCtrl", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitPlayerValidator"
  ]
}

### comp7.gui.prb_control.entities.squad.actions_validator._Comp7PlayerValidator._Comp7PlayerValidator__getPlayersRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator._Comp7PlayerValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator._Comp7PlayerValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator._Comp7PlayerValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator._Comp7SlotValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.CommanderValidator"
  ]
}

### comp7.gui.prb_control.entities.squad.actions_validator._Comp7SlotValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator._Comp7SlotValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator._Comp7VehiclesValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator"
  ]
}

### comp7.gui.prb_control.entities.squad.actions_validator._PrimeTimeValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.CommanderValidator"
  ]
}

### comp7.gui.prb_control.entities.squad.actions_validator._PrimeTimeValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator._PrimeTimeValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator._UnitSlotsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitSlotsValidator"
  ]
}

### comp7.gui.prb_control.entities.squad.actions_validator._UnitSlotsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.squad.actions_validator._UnitSlotsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.squad.actions_validator.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.ActionsValidatorComposite — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.BaseActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.actions_validator.CommanderValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.CommanderValidator._isEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.CommanderValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.ExceptDevModeValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.actions_validator.Comp7SquadActionsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.Comp7SquadActionsValidator._createPlayerValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.Comp7SquadActionsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.Comp7SquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.Comp7SquadActionsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.Comp7SquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.Comp7SquadActionsValidator — INHERITS → gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.actions_validator.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.canStartSearch (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.cancelSearch (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.createPlatoon (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.destroyUI (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getChannelController (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getFunctionalState (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPermissions (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPopoverParams (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPrbEntity (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getQueueType (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getSquadManStates (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInCoolDown (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInPlatoon (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInQueue (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInSearch (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.leavePlatoon (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.setPopoverParams (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.startSearch (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.actions_validator.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createLevelsValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.actions_validator.UNIT_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.actions_validator.UnitPlayerValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.UnitPlayerValidator._validate (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.UnitPlayerValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.actions_validator.UnitSlotsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.UnitSlotsValidator._validate (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.UnitSlotsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult._make (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult._replace (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult — DECLARES_PROPERTY → comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult — DECLARES_PROPERTY → comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult — DECLARES_PROPERTY → comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.actions_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.actions_validator._Comp7ModeStatusValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator._Comp7ModeStatusValidator._Comp7ModeStatusValidator__isModeOfflineForPlayer (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator._Comp7ModeStatusValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator._Comp7ModeStatusValidator._validate (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator._Comp7ModeStatusValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.actions_validator._Comp7PlayerValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator._Comp7PlayerValidator._Comp7PlayerValidator__getPlayersRanks (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator._Comp7PlayerValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator._Comp7PlayerValidator._validate (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator._Comp7PlayerValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitPlayerValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.actions_validator._Comp7SlotValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator._Comp7SlotValidator._validate (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator._Comp7SlotValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.actions_validator._Comp7VehiclesValidator — INHERITS → gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.actions_validator._PrimeTimeValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator._PrimeTimeValidator._validate (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator._PrimeTimeValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.CommanderValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.actions_validator._UnitSlotsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.squad.actions_validator._UnitSlotsValidator._validate (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.actions_validator._UnitSlotsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitSlotsValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.actions_validator — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.prb_control.entities.squad.actions_validator — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:58Z | runtime_introspection | Read-only REPL inventory: 160 symbols and 160 relationships.
