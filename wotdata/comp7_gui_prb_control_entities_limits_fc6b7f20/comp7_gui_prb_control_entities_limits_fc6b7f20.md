# comp7.gui.prb_control.entities.limits runtime API

- Module: comp7.gui.prb_control.entities.limits
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:55Z
- Symbols: 101
- Resources: 0

## Runtime symbols

### comp7.gui.prb_control.entities.limits

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "Comp7TrainingLimits", 
    "Comp7TrainingVehicleLimits", 
    "IComp7Controller", 
    "ITeamLimit", 
    "LimitsCollection", 
    "MaxPlayersNumber", 
    "ObserverInTeamIsValid", 
    "PREBATTLE_MAX_OBSERVERS_IN_TEAM", 
    "PREBATTLE_RESTRICTION", 
    "PREBATTLE_ROSTER", 
    "PREBATTLE_TYPE", 
    "ROLE_TYPE", 
    "TeamAllPlayersReady", 
    "TeamIsValid", 
    "TeamNoPlayersInBattle", 
    "TrainingVehicleIsValid", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "getVehicleType", 
    "prb_getters", 
    "viewvalues"
  ]
}

### comp7.gui.prb_control.entities.limits.Comp7TrainingLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.limits.LimitsCollection"
  ]
}

### comp7.gui.prb_control.entities.limits.Comp7TrainingVehicleLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Comp7TrainingVehicleLimits__comp7Controller", 
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.training.legacy.limits.TrainingVehicleIsValid"
  ]
}

### comp7.gui.prb_control.entities.limits.Comp7TrainingVehicleLimits.check

- Kind: method
- Signature: (self, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.Comp7TrainingVehicleLimits", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teamLimits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/limits.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.IComp7Controller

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

### comp7.gui.prb_control.entities.limits.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

### comp7.gui.prb_control.entities.limits.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

### comp7.gui.prb_control.entities.limits.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

### comp7.gui.prb_control.entities.limits.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

### comp7.gui.prb_control.entities.limits.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

### comp7.gui.prb_control.entities.limits.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

### comp7.gui.prb_control.entities.limits.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

### comp7.gui.prb_control.entities.limits.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

### comp7.gui.prb_control.entities.limits.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

### comp7.gui.prb_control.entities.limits.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

### comp7.gui.prb_control.entities.limits.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

### comp7.gui.prb_control.entities.limits.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

### comp7.gui.prb_control.entities.limits.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

### comp7.gui.prb_control.entities.limits.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

### comp7.gui.prb_control.entities.limits.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

### comp7.gui.prb_control.entities.limits.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller"
}

### comp7.gui.prb_control.entities.limits.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.IComp7Controller", 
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

### comp7.gui.prb_control.entities.limits.ITeamLimit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.prb_control.entities.limits.ITeamLimit.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.ITeamLimit", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rosters", 
      "team", 
      "teamLimits"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.LimitsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getEntity", 
    "clear", 
    "isMaxCountValid", 
    "isTeamValid", 
    "isTeamsValid", 
    "isVehicleValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.prb_control.entities.limits.LimitsCollection._getEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.LimitsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.LimitsCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.LimitsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.LimitsCollection.isMaxCountValid

- Kind: method
- Signature: (self, team, assigned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.LimitsCollection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "team", 
      "assigned"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.LimitsCollection.isTeamValid

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.LimitsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.LimitsCollection.isTeamsValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.LimitsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.LimitsCollection.isVehicleValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.LimitsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.MaxPlayersNumber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_MaxPlayersNumber__getPlayerRolesNumber", 
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.ITeamLimit"
  ]
}

### comp7.gui.prb_control.entities.limits.MaxPlayersNumber._MaxPlayersNumber__getPlayerRolesNumber

- Kind: method
- Signature: (self, teamInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.MaxPlayersNumber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teamInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/limits.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.MaxPlayersNumber.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.MaxPlayersNumber", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rosters", 
      "team", 
      "teamLimits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/limits.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.ObserverInTeamIsValid

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ObserverInTeamIsValid__isAllObservers", 
    "check", 
    "itemsCache"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.AbstractTeamIsValid"
  ]
}

### comp7.gui.prb_control.entities.limits.ObserverInTeamIsValid._ObserverInTeamIsValid__isAllObservers

- Kind: method
- Signature: (cls, accountsInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.ObserverInTeamIsValid", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "accountsInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/limits.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.ObserverInTeamIsValid.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.ObserverInTeamIsValid", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rosters", 
      "team", 
      "teamLimits"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/limits.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.PREBATTLE_MAX_OBSERVERS_IN_TEAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "CREW_NOT_FULL", 
    "HAS_PLAYER_IN_BATTLE", 
    "LIMIT_AMMO", 
    "LIMIT_AT_SPG", 
    "LIMIT_CLASSES", 
    "LIMIT_CLASS_LEVEL", 
    "LIMIT_COMPONENTS", 
    "LIMIT_HEAVY_TANK", 
    "LIMIT_LEVEL", 
    "LIMIT_LIGHT_TANK", 
    "LIMIT_MAX_COUNT", 
    "LIMIT_MAX_OBSERVERS", 
    "LIMIT_MEDIUM_TANK", 
    "LIMIT_MIN_COUNT", 
    "LIMIT_NATIONS", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_SHELLS", 
    "LIMIT_SPG", 
    "LIMIT_TAGS", 
    "LIMIT_TOTAL_LEVEL", 
    "LIMIT_VEHICLES", 
    "PREVIEW_VEHICLE_IS_PRESENT", 
    "SERVER_LIMITS", 
    "TEAM_IS_IN_QUEUE", 
    "TUTORIAL_NOT_FINISHED", 
    "UNDEFINED", 
    "UNIT_NOT_FULL", 
    "UNSUITABLE_VEHICLE_FOR_BATTLE_ROYALE", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CLASS_LIMITS", 
    "VEHICLE_EPIC_ONLY", 
    "VEHICLE_GROUP_IS_NOT_READY", 
    "VEHICLE_GROUP_MIN", 
    "VEHICLE_GROUP_REQUIRED", 
    "VEHICLE_IGR_RENTALS_IS_OVER", 
    "VEHICLE_INVALID_STATES", 
    "VEHICLE_IN_BATTLE", 
    "VEHICLE_IN_PREMIUM_IGR_ONLY", 
    "VEHICLE_NOT_PRESENT", 
    "VEHICLE_NOT_READY", 
    "VEHICLE_NOT_SUPPORTED", 
    "VEHICLE_RENTALS_IS_OVER", 
    "VEHICLE_ROAMING", 
    "VEHICLE_ROTATION_GROUP_LOCKED", 
    "VEHICLE_TELECOM_RENTALS_IS_OVER", 
    "VEHICLE_WILL_BE_UNLOCKED", 
    "VEHICLE_WOT_PLUS_EXCLUSIVE_UNAVAILABLE", 
    "getVehClassRestrictions", 
    "getVehClassTags", 
    "inVehClassLimit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION.getVehClassTags

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION.inVehClassLimit

- Kind: method
- Signature: (cls, search)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "search"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.PREBATTLE_ROSTER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "ASSIGNED", 
    "ASSIGNED_IN_TEAM1", 
    "ASSIGNED_IN_TEAM2", 
    "PREBATTLE_RANGES", 
    "UNASSIGNED", 
    "UNASSIGNED_IN_TEAM1", 
    "UNASSIGNED_IN_TEAM2", 
    "UNKNOWN", 
    "getRange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.prb_control.entities.limits.PREBATTLE_ROSTER.getRange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.PREBATTLE_ROSTER", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "pbType", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### comp7.gui.prb_control.entities.limits.ROLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ATSPG_ASSAULT", 
    "ATSPG_SNIPER", 
    "ATSPG_SUPPORT", 
    "ATSPG_UNIVERSAL", 
    "HT_ASSAULT", 
    "HT_BREAK", 
    "HT_SUPPORT", 
    "HT_UNIVERSAL", 
    "LT_SCOUT", 
    "LT_SUPPORT", 
    "LT_UNIVERSAL", 
    "MT_ASSAULT", 
    "MT_SNIPER", 
    "MT_SUPPORT", 
    "MT_UNIVERSAL", 
    "NOT_DEFINED", 
    "SPG"
  ], 
  "bases": []
}

### comp7.gui.prb_control.entities.limits.TeamAllPlayersReady

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TeamAllPlayersReady__isPlayerNotReady", 
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.AbstractTeamIsValid"
  ]
}

### comp7.gui.prb_control.entities.limits.TeamAllPlayersReady._TeamAllPlayersReady__isPlayerNotReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.TeamAllPlayersReady", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.TeamAllPlayersReady.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.TeamAllPlayersReady", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rosters", 
      "team", 
      "teamLimits"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.TeamIsValid

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.AbstractTeamIsValid"
  ]
}

### comp7.gui.prb_control.entities.limits.TeamIsValid.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.TeamIsValid", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rosters", 
      "team", 
      "teamLimits"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.TeamNoPlayersInBattle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TeamNoPlayersInBattle__isPlayerInBattle", 
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.ITeamLimit"
  ]
}

### comp7.gui.prb_control.entities.limits.TeamNoPlayersInBattle._TeamNoPlayersInBattle__isPlayerInBattle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.TeamNoPlayersInBattle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.TeamNoPlayersInBattle.check

- Kind: method
- Signature: (self, rosters, team, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.TeamNoPlayersInBattle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rosters", 
      "team", 
      "teamLimits"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/limits.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.TrainingVehicleIsValid

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.VehicleIsValid"
  ]
}

### comp7.gui.prb_control.entities.limits.TrainingVehicleIsValid.check

- Kind: method
- Signature: (self, teamLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.limits.TrainingVehicleIsValid", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teamLimits"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/limits.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### comp7.gui.prb_control.entities.limits.getVehicleType

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.limits.viewvalues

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

- comp7.gui.prb_control.entities.limits.Comp7TrainingLimits — INHERITS → gui.prb_control.entities.base.limits.LimitsCollection (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.Comp7TrainingVehicleLimits — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.Comp7TrainingVehicleLimits.check (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.Comp7TrainingVehicleLimits — INHERITS → gui.prb_control.entities.training.legacy.limits.TrainingVehicleIsValid (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.limits.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.limits.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.limits.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.limits.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.limits.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.limits.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.limits.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.limits.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.limits.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.limits.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.limits.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.limits.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.limits.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.limits.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.limits.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.limits.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.prb_control.entities.limits.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.ITeamLimit — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.ITeamLimit.check (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.ITeamLimit — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.LimitsCollection — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.LimitsCollection._getEntity (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.LimitsCollection — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.LimitsCollection.clear (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.LimitsCollection — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.LimitsCollection.isMaxCountValid (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.LimitsCollection — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.LimitsCollection.isTeamValid (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.LimitsCollection — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.LimitsCollection.isTeamsValid (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.LimitsCollection — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.LimitsCollection.isVehicleValid (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.LimitsCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.MaxPlayersNumber — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.MaxPlayersNumber._MaxPlayersNumber__getPlayerRolesNumber (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.MaxPlayersNumber — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.MaxPlayersNumber.check (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.MaxPlayersNumber — INHERITS → gui.prb_control.entities.base.limits.ITeamLimit (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.ObserverInTeamIsValid — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.ObserverInTeamIsValid._ObserverInTeamIsValid__isAllObservers (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.ObserverInTeamIsValid — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.ObserverInTeamIsValid.check (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.ObserverInTeamIsValid — INHERITS → gui.prb_control.entities.base.limits.AbstractTeamIsValid (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.PREBATTLE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.PREBATTLE_ROSTER — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.PREBATTLE_ROSTER.getRange (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.PREBATTLE_ROSTER — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.TeamAllPlayersReady — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.TeamAllPlayersReady._TeamAllPlayersReady__isPlayerNotReady (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.TeamAllPlayersReady — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.TeamAllPlayersReady.check (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.TeamAllPlayersReady — INHERITS → gui.prb_control.entities.base.limits.AbstractTeamIsValid (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.TeamIsValid — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.TeamIsValid.check (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.TeamIsValid — INHERITS → gui.prb_control.entities.base.limits.AbstractTeamIsValid (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.TeamNoPlayersInBattle — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.TeamNoPlayersInBattle._TeamNoPlayersInBattle__isPlayerInBattle (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.TeamNoPlayersInBattle — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.TeamNoPlayersInBattle.check (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.TeamNoPlayersInBattle — INHERITS → gui.prb_control.entities.base.limits.ITeamLimit (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits.TrainingVehicleIsValid — DECLARES_METHOD → comp7.gui.prb_control.entities.limits.TrainingVehicleIsValid.check (Runtime class dictionary)
- comp7.gui.prb_control.entities.limits.TrainingVehicleIsValid — INHERITS → gui.prb_control.entities.base.limits.VehicleIsValid (Runtime class __bases__)
- comp7.gui.prb_control.entities.limits — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- comp7.gui.prb_control.entities.limits — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- comp7.gui.prb_control.entities.limits — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:55Z | runtime_introspection | Read-only REPL inventory: 101 symbols and 98 relationships.
