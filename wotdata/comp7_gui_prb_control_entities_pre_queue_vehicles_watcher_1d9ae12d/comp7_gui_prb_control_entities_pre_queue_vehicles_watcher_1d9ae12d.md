# comp7.gui.prb_control.entities.pre_queue.vehicles_watcher runtime API

- Module: comp7.gui.prb_control.entities.pre_queue.vehicles_watcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:57Z
- Symbols: 122
- Resources: 0

## Runtime symbols

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BATTLE_MODE_VEH_TAGS_EXCEPT_COMP7", 
    "Comp7VehiclesWatcher", 
    "Configs", 
    "IComp7Controller", 
    "IItemsCache", 
    "ILobbyContext", 
    "LimitedLevelVehiclesWatcher", 
    "RestrictedVehiclesWatcher", 
    "absolute_import", 
    "chain", 
    "dependency", 
    "server_settings", 
    "typing"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_Comp7VehiclesWatcher__comp7Ctrl", 
    "_Comp7VehiclesWatcher__itemsCache", 
    "_Comp7VehiclesWatcher__lobbyContext", 
    "_Comp7VehiclesWatcher__onServerSettingsChanged", 
    "_getAllowedVehicleTypes", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher", 
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher._Comp7VehiclesWatcher__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher._getAllowedVehicleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/pre_queue/vehicles_watcher.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onClear"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/pre_queue/vehicles_watcher.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher._getValidLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/pre_queue/vehicles_watcher.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/pre_queue/vehicles_watcher.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/pre_queue/vehicles_watcher.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMP7_CONFIG", 
    "COMP7_RANKS_CONFIG", 
    "COMP7_REWARDS_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller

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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller", 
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

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache"
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext"
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_LimitedLevelVehiclesWatcher__itemsCache", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onClear"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getValidLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_RestrictedVehiclesWatcher__itemsCache", 
    "_getAllowedVehicleTypes", 
    "_getForbiddenVehicleClasses", 
    "_getForbiddenVehicleTypes", 
    "_getUnsuitableVehicles", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getAllowedVehicleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleClasses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onClear"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher._Comp7VehiclesWatcher__onServerSettingsChanged (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher._getValidLevels (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher.start (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher.stop (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Comp7VehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.init (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.update (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.items (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.clear (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getBattlesCount (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getCredentials (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getGuiCtx (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getPeripheryName (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getRegionCode (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.getServerSettings (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isAccountComplete (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.setAccountComplete (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.setCredentials (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.setServerSettings (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.update (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.collectUiStats (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getValidLevels (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher.stop (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleClasses (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleTypes (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher.stop (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher — IMPORTS → helpers.server_settings (Runtime module namespace reference)
- comp7.gui.prb_control.entities.pre_queue.vehicles_watcher — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:57Z | runtime_introspection | Read-only REPL inventory: 122 symbols and 126 relationships.
