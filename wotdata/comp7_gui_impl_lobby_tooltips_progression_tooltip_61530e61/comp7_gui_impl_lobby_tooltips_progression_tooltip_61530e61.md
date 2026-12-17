# comp7.gui.impl.lobby.tooltips.progression_tooltip runtime API

- Module: comp7.gui.impl.lobby.tooltips.progression_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:47Z
- Symbols: 114
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.tooltips.progression_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "IComp7Controller", 
    "ProgressionTooltip", 
    "ProgressionTooltipModel", 
    "R", 
    "SeasonName", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "comp7_model_helpers", 
    "comp7_qualification_helpers", 
    "comp7_shared", 
    "dependency", 
    "getSeasonNameEnum"
  ]
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller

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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ProgressionTooltip__comp7Controller", 
    "_ProgressionTooltip__updateData", 
    "_ProgressionTooltip__updateProgressionData", 
    "_ProgressionTooltip__updateQualificationdata", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip._ProgressionTooltip__updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/progression_tooltip.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip._ProgressionTooltip__updateProgressionData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/progression_tooltip.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip._ProgressionTooltip__updateQualificationdata

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/progression_tooltip.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/progression_tooltip.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tooltips/progression_tooltip.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "divisionInfo", 
    "getCurrentScore", 
    "getDivisionInfoType", 
    "getEarnedRankInactivityPerBattle", 
    "getHasRankInactivity", 
    "getQualificationModelType", 
    "getRank", 
    "getRankInactivityCount", 
    "getRankInactivityPointsCount", 
    "getSeasonName", 
    "getTopPercentage", 
    "qualificationModel", 
    "setCurrentScore", 
    "setEarnedRankInactivityPerBattle", 
    "setHasRankInactivity", 
    "setRank", 
    "setRankInactivityCount", 
    "setRankInactivityPointsCount", 
    "setSeasonName", 
    "setTopPercentage"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_tooltip_model.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.divisionInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getCurrentScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_tooltip_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getDivisionInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_tooltip_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getEarnedRankInactivityPerBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_tooltip_model.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getHasRankInactivity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_tooltip_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getQualificationModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_tooltip_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_tooltip_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getRankInactivityCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_tooltip_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getRankInactivityPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_tooltip_model.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getSeasonName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_tooltip_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getTopPercentage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_tooltip_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.qualificationModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setCurrentScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_tooltip_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setEarnedRankInactivityPerBattle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_tooltip_model.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setHasRankInactivity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_tooltip_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_tooltip_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setRankInactivityCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_tooltip_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setRankInactivityPointsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_tooltip_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setSeasonName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_tooltip_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setTopPercentage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/progression_tooltip_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.SeasonName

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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl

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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings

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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings", 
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

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.progression_tooltip.getSeasonNameEnum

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

- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getDivisionInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getEarnedRankInactivityPerBattle (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getHasRankInactivity (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getQualificationModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getRank (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getRankInactivityCount (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getRankInactivityPointsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.getTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setEarnedRankInactivityPerBattle (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setHasRankInactivity (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setRank (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setRankInactivityCount (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setRankInactivityPointsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.setTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.divisionInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel.qualificationModel (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip._ProgressionTooltip__updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip._ProgressionTooltip__updateProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip._ProgressionTooltip__updateQualificationdata (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ProgressionTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.SeasonName — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings — DECLARES_METHOD → comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.flags (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.model (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.proxy (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.progression_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.progression_tooltip — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_model_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.tooltips.progression_tooltip — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.tooltips.progression_tooltip — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.impl.lobby.tooltips.progression_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:47Z | runtime_introspection | Read-only REPL inventory: 114 symbols and 119 relationships.
