# comp7.gui.prb_control.entities.scheduler runtime API

- Module: comp7.gui.prb_control.entities.scheduler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:57Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### comp7.gui.prb_control.entities.scheduler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseScheduler", 
    "BigWorld", 
    "Comp7Scheduler", 
    "IComp7Controller", 
    "LeavePrbAction", 
    "PrimeTimeStatus", 
    "R", 
    "SystemMessages", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "g_eventDispatcher", 
    "prbDispatcherProperty"
  ]
}

### comp7.gui.prb_control.entities.scheduler.BaseScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### comp7.gui.prb_control.entities.scheduler.BaseScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.BaseScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/scheduler.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.scheduler.BaseScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.BaseScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/scheduler.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.scheduler.Comp7Scheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Comp7Scheduler__checkLeave", 
    "_Comp7Scheduler__doLeave", 
    "_Comp7Scheduler__update", 
    "comp7Controller", 
    "fini", 
    "init", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

### comp7.gui.prb_control.entities.scheduler.Comp7Scheduler._Comp7Scheduler__checkLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.Comp7Scheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/scheduler.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.scheduler.Comp7Scheduler._Comp7Scheduler__doLeave

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.Comp7Scheduler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.prb_control.entities.scheduler.Comp7Scheduler._Comp7Scheduler__update

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.Comp7Scheduler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/scheduler.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.scheduler.Comp7Scheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.Comp7Scheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/scheduler.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.scheduler.Comp7Scheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.Comp7Scheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/scheduler.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.scheduler.Comp7Scheduler.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.Comp7Scheduler"
}

### comp7.gui.prb_control.entities.scheduler.IComp7Controller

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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller"
}

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.scheduler.IComp7Controller", 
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

### comp7.gui.prb_control.entities.scheduler.LeavePrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ignoreConfirmation", 
    "isExit", 
    "parent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.prb_control.entities.scheduler.PrimeTimeStatus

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

### comp7.gui.prb_control.entities.scheduler.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.scheduler.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### comp7.gui.prb_control.entities.scheduler.prbDispatcherProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.prb_control.entities.scheduler.BaseScheduler — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.BaseScheduler.fini (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.BaseScheduler — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.BaseScheduler.init (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.BaseScheduler — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- comp7.gui.prb_control.entities.scheduler.Comp7Scheduler — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.Comp7Scheduler._Comp7Scheduler__checkLeave (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.Comp7Scheduler — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.Comp7Scheduler._Comp7Scheduler__doLeave (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.Comp7Scheduler — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.Comp7Scheduler._Comp7Scheduler__update (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.Comp7Scheduler — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.Comp7Scheduler.fini (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.Comp7Scheduler — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.Comp7Scheduler.init (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.Comp7Scheduler — DECLARES_PROPERTY → comp7.gui.prb_control.entities.scheduler.Comp7Scheduler.prbDispatcher (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.Comp7Scheduler — INHERITS → gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.scheduler.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.scheduler.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.scheduler.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.scheduler.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.scheduler.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.scheduler.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.scheduler.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.scheduler.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.scheduler.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.scheduler.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.scheduler.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.scheduler.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.scheduler.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.scheduler.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.scheduler.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.scheduler.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.scheduler.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.prb_control.entities.scheduler.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.prb_control.entities.scheduler.LeavePrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.scheduler.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.prb_control.entities.scheduler.prbDispatcherProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- comp7.gui.prb_control.entities.scheduler — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- comp7.gui.prb_control.entities.scheduler — IMPORTS → BigWorld (Runtime module namespace reference)
- comp7.gui.prb_control.entities.scheduler — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- comp7.gui.prb_control.entities.scheduler — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7.gui.prb_control.entities.scheduler — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:57Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 79 relationships.
