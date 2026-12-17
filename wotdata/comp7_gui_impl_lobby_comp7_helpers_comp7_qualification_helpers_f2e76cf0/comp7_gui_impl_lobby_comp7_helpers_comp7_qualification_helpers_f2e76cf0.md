# comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers runtime API

- Module: comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:05Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BATTLE_STATES", 
    "BattleState", 
    "BattleStatuses", 
    "IComp7Controller", 
    "QualificationBattle", 
    "absolute_import", 
    "dependency", 
    "fillViewModelsArray", 
    "setQualificationBattles", 
    "setQualificationInfo", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.BattleState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFEAT", 
    "INPROGRESS", 
    "NOTPLAYED", 
    "VICTORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.BattleStatuses

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DESERTER", 
    "FINISHED_RANGE", 
    "FINISHED_WITH_ERROR", 
    "LOSE", 
    "STARTED", 
    "STARTED_RANGE", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller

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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller", 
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

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getState", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/qualification_battle.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/qualification_battle.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/qualification_battle.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.fillViewModelsArray

- Kind: function
- Signature: (viewModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "viewModels", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.setQualificationBattles

- Kind: function
- Signature: (qualificationArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "qualificationArray"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_qualification_helpers.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.setQualificationInfo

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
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

- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.BattleState — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.BattleStatuses — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle.getState (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle.setState (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers.QualificationBattle — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:05Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 69 relationships.
