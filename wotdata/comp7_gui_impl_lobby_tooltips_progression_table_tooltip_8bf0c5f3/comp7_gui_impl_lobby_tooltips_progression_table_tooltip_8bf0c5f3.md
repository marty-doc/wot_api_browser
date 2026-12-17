# comp7.gui.impl.lobby.tooltips.progression_table_tooltip runtime API

- Module: comp7.gui.impl.lobby.tooltips.progression_table_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:47Z
- Symbols: 110
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "IComp7Controller", 
    "ProgressionItemModel", 
    "ProgressionTableTooltip", 
    "ProgressionTableTooltipModel", 
    "R", 
    "SeasonName", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "comp7_model_helpers", 
    "comp7_shared", 
    "dependency", 
    "getSeasonNameEnum", 
    "meta_view_helper"
  ]
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller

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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getHasRankInactivity", 
    "setHasRankInactivity"
  ], 
  "bases": [
    "comp7.gui.impl.gen.view_models.views.lobby.progression_item_base_model.ProgressionItemBaseModel"
  ]
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/progression_item_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel.getHasRankInactivity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/progression_item_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel.setHasRankInactivity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/progression_item_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ProgressionTableTooltip__comp7Controller", 
    "_ProgressionTableTooltip__setupRanksTable", 
    "_ProgressionTableTooltip__updateTooltipProgressionData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip._ProgressionTableTooltip__setupRanksTable

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/progression_table_tooltip.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip._ProgressionTableTooltip__updateTooltipProgressionData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/progression_table_tooltip.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/progression_table_tooltip.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/progression_table_tooltip.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getCurrentScore", 
    "getEarnedRankInactivityPerBattle", 
    "getItems", 
    "getItemsType", 
    "getRankInactivityCount", 
    "getRankInactivityPointsCount", 
    "getSeasonName", 
    "setCurrentScore", 
    "setEarnedRankInactivityPerBattle", 
    "setItems", 
    "setRankInactivityCount", 
    "setRankInactivityPointsCount", 
    "setSeasonName"
  ], 
  "bases": [
    "comp7.gui.impl.gen.view_models.views.lobby.meta_view.progression_base_model.ProgressionBaseModel"
  ]
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_table_tooltip_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getCurrentScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_table_tooltip_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getEarnedRankInactivityPerBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_table_tooltip_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_table_tooltip_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_table_tooltip_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getRankInactivityCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_table_tooltip_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getRankInactivityPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_table_tooltip_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getSeasonName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_table_tooltip_model.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setCurrentScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_table_tooltip_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setEarnedRankInactivityPerBattle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_table_tooltip_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_table_tooltip_model.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setRankInactivityCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_table_tooltip_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setRankInactivityPointsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_table_tooltip_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setSeasonName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_table_tooltip_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.SeasonName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.progression_table_tooltip.getSeasonNameEnum

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "modeController", 
      "seasonNameClazz", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/comp7_core_helpers/comp7_core_model_helpers.py", 
    "first_line": 28, 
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

- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel.getHasRankInactivity (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel.setHasRankInactivity (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionItemModel — INHERITS → comp7.gui.impl.gen.view_models.views.lobby.progression_item_base_model.ProgressionItemBaseModel (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getEarnedRankInactivityPerBattle (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getItems (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getItemsType (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getRankInactivityCount (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getRankInactivityPointsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.getSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setEarnedRankInactivityPerBattle (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setItems (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setRankInactivityCount (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setRankInactivityPointsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel.setSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltipModel — INHERITS → comp7.gui.impl.gen.view_models.views.lobby.meta_view.progression_base_model.ProgressionBaseModel (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip._ProgressionTableTooltip__setupRanksTable (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip._ProgressionTableTooltip__updateTooltipProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ProgressionTableTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.SeasonName — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.flags (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.model (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.proxy (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_model_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip — IMPORTS → comp7.gui.impl.lobby.meta_view.meta_view_helper (Runtime module namespace reference)
- comp7.gui.impl.lobby.tooltips.progression_table_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:47Z | runtime_introspection | Read-only REPL inventory: 110 symbols and 115 relationships.
