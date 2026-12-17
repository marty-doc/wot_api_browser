# gui.game_control.extension_stubs.comp7_controller runtime API

- Module: gui.game_control.extension_stubs.comp7_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:29Z
- Symbols: 151
- Resources: 0

## Runtime symbols

### gui.game_control.extension_stubs.comp7_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "Comp7Controller", 
    "Event", 
    "IComp7Controller", 
    "PrimeTimeStatus", 
    "absolute_import"
  ]
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 88, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "fini", 
    "getActualSeasonNumber", 
    "getAlertBlock", 
    "getAllSeasons", 
    "getClosestStateChangeTime", 
    "getCurrentCycleID", 
    "getCurrentCycleInfo", 
    "getCurrentOrNextActiveCycleNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getEventEndTimestamp", 
    "getLeftTimeToPrimeTimesEnd", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getModeSettings", 
    "getNextSeason", 
    "getPeriodInfo", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getPreviousSeason", 
    "getPrimeTimeStatus", 
    "getPrimeTimes", 
    "getPrimeTimesForDay", 
    "getQuestsTimerLeft", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getSeason", 
    "getSeasonsPassed", 
    "getStatsSeasonsKeys", 
    "getTimer", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasAnySeason", 
    "hasAvailablePrimeTimeServers", 
    "hasConfiguredPrimeTimeServers", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasPrimeTimesLeftForCurrentCycle", 
    "hasPrimeTimesPassedForCurrentCycle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isBattlesPossible", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isInPrimeTime", 
    "isModePrbActive", 
    "isNotSet", 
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
    "isWithinSeasonTime", 
    "leaderboard", 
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
    "skeletons.gui.game_control.IComp7Controller"
  ]
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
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
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getAllSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getClosestStateChangeTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getCurrentCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getCurrentOrNextActiveCycleNumber

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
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
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getLeftTimeToPrimeTimesEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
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
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getNextSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getPeriodInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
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
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getPreviousSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getPrimeTimesForDay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "selectedTime", 
      "groupIdentical"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getQuestsTimerLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getSeason

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getSeasonsPassed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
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
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.hasAnySeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.hasAvailablePrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.hasConfiguredPrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.hasPrimeTimesLeftForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.hasPrimeTimesPassedForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isBattlesPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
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
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isInPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isNotSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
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
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.Comp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.Comp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/extension_stubs/comp7_controller.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller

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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller"
}

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.extension_stubs.comp7_controller.IComp7Controller", 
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

### gui.game_control.extension_stubs.comp7_controller.PrimeTimeStatus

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.fini (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getActualSeasonNumber (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getAlertBlock (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getAllSeasons (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getClosestStateChangeTime (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getCurrentCycleID (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getCurrentSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getEventEndTimestamp (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getModeSettings (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getNextSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getPeriodInfo (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getPreannouncedSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getPreviousSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getPrimeTimeStatus (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getPrimeTimes (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getPrimeTimesForDay (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getQuestsTimerLeft (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getRanksConfig (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getRatingForSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getRoleEquipment (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getSeasonsPassed (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getTimer (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getViewData (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.getYearlyRewards (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.hasActiveSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.hasAnySeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.hasAvailablePrimeTimeServers (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.hasPlayableVehicle (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.hasSuitableVehicles (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isAvailable (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isBattlesPossible (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isEliteForSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isEnabled (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isFrozen (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isInPreannounceState (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isInPrimeTime (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isModePrbActive (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isNotSet (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isQualificationActive (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isSuitableVehicle (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isTrainingEnabled (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isWithinSeasonTime (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.preannounceSeasonId (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.updateEntitlementsCache (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.activityPoints (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.banDuration (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.bans (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.battleModifiers (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isBanned (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isElite (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.isOffline (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.leaderboard (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.progression (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.qualificationState (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.rating (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.subModes (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.Comp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.Comp7Controller — INHERITS → skeletons.gui.game_control.IComp7Controller (Runtime class __bases__)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getRanksConfig (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getViewData (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isAvailable (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isEnabled (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isFrozen (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isModePrbActive (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isQualificationActive (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_METHOD → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.activityPoints (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.banDuration (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.bans (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.battleModifiers (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isBanned (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isElite (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.isOffline (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.leaderboard (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.progression (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.qualificationState (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.rating (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.subModes (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — DECLARES_PROPERTY → gui.game_control.extension_stubs.comp7_controller.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.extension_stubs.comp7_controller.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.extension_stubs.comp7_controller.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.extension_stubs.comp7_controller — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:29Z | runtime_introspection | Read-only REPL inventory: 151 symbols and 152 relationships.
