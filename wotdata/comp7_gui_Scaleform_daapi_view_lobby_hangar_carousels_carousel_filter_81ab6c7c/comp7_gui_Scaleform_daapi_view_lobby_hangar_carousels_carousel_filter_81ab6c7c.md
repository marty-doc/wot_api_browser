# comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter runtime API

- Module: comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:03Z
- Symbols: 89
- Resources: 0

## Runtime symbols

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLEPASS_CAROUSEL_FILTER_1", 
    "BATTLEPASS_CAROUSEL_FILTER_CLIENT_1", 
    "BattlePassCarouselFilter", 
    "BattlePassCriteriesGroup", 
    "COMP7_CAROUSEL_FILTER_1", 
    "COMP7_CAROUSEL_FILTER_2", 
    "COMP7_CAROUSEL_FILTER_3", 
    "COMP7_CAROUSEL_FILTER_CLIENT_1", 
    "Comp7CarouselFilter", 
    "Comp7CriteriesGroup", 
    "EventCriteriesGroup", 
    "IComp7Controller", 
    "REQ_CRITERIA", 
    "absolute_import", 
    "dependency"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BATTLEPASS_CAROUSEL_FILTER_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BATTLEPASS_CAROUSEL_FILTER_CLIENT_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BattlePassCarouselFilter__battlePassController", 
    "load", 
    "save"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CarouselFilter"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCarouselFilter.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/battle_pass_carousel_filter.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCarouselFilter.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/battle_pass_carousel_filter.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BattlePassCriteriesGroup__addGeneralBattlePassCriteria", 
    "_BattlePassCriteriesGroup__battlePassController", 
    "_BattlePassCriteriesGroup__isCommonProgression", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CustomizationCriteriesGroup"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup._BattlePassCriteriesGroup__addGeneralBattlePassCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/battle_pass_carousel_filter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup._BattlePassCriteriesGroup__isCommonProgression

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/battle_pass_carousel_filter.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup.update

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/battle_pass_carousel_filter.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.COMP7_CAROUSEL_FILTER_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.COMP7_CAROUSEL_FILTER_2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.COMP7_CAROUSEL_FILTER_3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.COMP7_CAROUSEL_FILTER_CLIENT_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7CarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7CriteriesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Comp7CriteriesGroup__comp7Controller", 
    "_comp7Criteria", 
    "update"
  ], 
  "bases": [
    "gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7CriteriesGroup._comp7Criteria

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7CriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/hangar/carousels/carousel_filter.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7CriteriesGroup.update

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7CriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/hangar/carousels/carousel_filter.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.EventCriteriesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isApplicableFor", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CriteriesGroup"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.EventCriteriesGroup.isApplicableFor

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.EventCriteriesGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.EventCriteriesGroup.update

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.EventCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller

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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller"
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller", 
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

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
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

- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCarouselFilter — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCarouselFilter.load (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCarouselFilter — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCarouselFilter.save (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCarouselFilter — INHERITS → gui.filters.carousel_filter.CarouselFilter (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup._BattlePassCriteriesGroup__addGeneralBattlePassCriteria (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup._BattlePassCriteriesGroup__isCommonProgression (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup.update (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup — INHERITS → gui.filters.carousel_filter.CustomizationCriteriesGroup (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7CarouselFilter — INHERITS → gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7CriteriesGroup — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7CriteriesGroup._comp7Criteria (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7CriteriesGroup — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7CriteriesGroup.update (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7CriteriesGroup — INHERITS → gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.EventCriteriesGroup — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.EventCriteriesGroup.isApplicableFor (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.EventCriteriesGroup — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.EventCriteriesGroup.update (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.EventCriteriesGroup — INHERITS → gui.filters.carousel_filter.CriteriesGroup (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:03Z | runtime_introspection | Read-only REPL inventory: 89 symbols and 84 relationships.
