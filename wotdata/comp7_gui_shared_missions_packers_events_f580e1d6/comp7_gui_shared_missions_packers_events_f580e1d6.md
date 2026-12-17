# comp7.gui.shared.missions.packers.events runtime API

- Module: comp7.gui.shared.missions.packers.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:15Z
- Symbols: 123
- Resources: 0

## Runtime symbols

### comp7.gui.shared.missions.packers.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BonusConditionPacker", 
    "CardState", 
    "Comp7TokenQuestPacker", 
    "Comp7WeeklyQuestPacker", 
    "Comp7WeeklyQuestWidgetPacker", 
    "ConditionGroupModel", 
    "IComp7Controller", 
    "PT", 
    "PostBattleConditionPacker", 
    "PreformattedConditionModel", 
    "QuestCardModel", 
    "WeeklyQuestModel", 
    "absolute_import", 
    "dependency", 
    "findFirstConditionModel", 
    "getLastSeenQuestData", 
    "typing"
  ]
}

### comp7.gui.shared.missions.packers.events.BonusConditionPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_convertConditionIntoPreFormattedCondition", 
    "_pack", 
    "packWithPostBattleCondCheck"
  ], 
  "bases": [
    "gui.shared.missions.packers.conditions.UIConditionPacker"
  ]
}

### comp7.gui.shared.missions.packers.events.BonusConditionPacker._convertConditionIntoPreFormattedCondition

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.BonusConditionPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/conditions.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.BonusConditionPacker._pack

- Kind: method
- Signature: (self, event, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.BonusConditionPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/conditions.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.BonusConditionPacker.packWithPostBattleCondCheck

- Kind: method
- Signature: (self, event, model, isPostBattleConditionPresent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.BonusConditionPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "event", 
      "model", 
      "isPostBattleConditionPresent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/conditions.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.CardState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ACTIVE", 
    "COMPLETED", 
    "LOCKED_BY_INACTIVE_SEASON", 
    "LOCKED_BY_NO_X_VEHICLES", 
    "LOCKED_BY_PREVIOUS_QUEST", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.shared.missions.packers.events.Comp7TokenQuestPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.shared.missions.packers.events.Comp7TokenQuestPacker.getData

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.Comp7TokenQuestPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/shared/missions/packers/events.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Comp7WeeklyQuestPacker__comp7Controller", 
    "_Comp7WeeklyQuestPacker__getQuestState", 
    "_Comp7WeeklyQuestPacker__hasSuitableVehicles", 
    "_Comp7WeeklyQuestPacker__isComp7Available", 
    "_Comp7WeeklyQuestPacker__isUnavailablePeriod", 
    "getData", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker._Comp7WeeklyQuestPacker__getQuestState

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/shared/missions/packers/events.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker.getData

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/shared/missions/packers/events.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker.pack

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/shared/missions/packers/events.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestWidgetPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "pack"
  ], 
  "bases": [
    "comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker"
  ]
}

### comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestWidgetPacker.pack

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestWidgetPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/shared/missions/packers/events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.ConditionGroupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "setItems"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel"
  ]
}

### comp7.gui.shared.missions.packers.events.ConditionGroupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.ConditionGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/condition_group_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.ConditionGroupModel.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.ConditionGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/condition_group_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.ConditionGroupModel.setItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.ConditionGroupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/condition_group_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.IComp7Controller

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

### comp7.gui.shared.missions.packers.events.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

### comp7.gui.shared.missions.packers.events.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

### comp7.gui.shared.missions.packers.events.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

### comp7.gui.shared.missions.packers.events.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

### comp7.gui.shared.missions.packers.events.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

### comp7.gui.shared.missions.packers.events.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

### comp7.gui.shared.missions.packers.events.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

### comp7.gui.shared.missions.packers.events.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

### comp7.gui.shared.missions.packers.events.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

### comp7.gui.shared.missions.packers.events.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

### comp7.gui.shared.missions.packers.events.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

### comp7.gui.shared.missions.packers.events.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

### comp7.gui.shared.missions.packers.events.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

### comp7.gui.shared.missions.packers.events.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

### comp7.gui.shared.missions.packers.events.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

### comp7.gui.shared.missions.packers.events.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller"
}

### comp7.gui.shared.missions.packers.events.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.IComp7Controller", 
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

### comp7.gui.shared.missions.packers.events.PT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AFTER_CYCLE", 
    "AFTER_SEASON", 
    "ALL_NOT_AVAILABLE", 
    "ALL_NOT_AVAILABLE_END", 
    "ALL_NOT_SET", 
    "AVAILABLE", 
    "BEFORE_CYCLE", 
    "BEFORE_SEASON", 
    "BETWEEN_CYCLES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "NOT_SET", 
    "STANDALONE_NOT_AVAILABLE", 
    "STANDALONE_NOT_AVAILABLE_END", 
    "STANDALONE_NOT_SET", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.shared.missions.packers.events.PostBattleConditionPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_convertConditionIntoPreFormattedCondition", 
    "_pack", 
    "getPlayBattleCondition", 
    "packDefaultCondition"
  ], 
  "bases": [
    "gui.shared.missions.packers.conditions.UIConditionPacker"
  ]
}

### comp7.gui.shared.missions.packers.events.PostBattleConditionPacker._convertConditionIntoPreFormattedCondition

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.PostBattleConditionPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/conditions.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.PostBattleConditionPacker._pack

- Kind: method
- Signature: (self, event, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.PostBattleConditionPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/conditions.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.PostBattleConditionPacker.getPlayBattleCondition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.PostBattleConditionPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "event", 
      "packer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/conditions.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.PostBattleConditionPacker.packDefaultCondition

- Kind: method
- Signature: (cls, event, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.PostBattleConditionPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "event", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/conditions.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getCurrent", 
    "getDescrData", 
    "getEarned", 
    "getIconKey", 
    "getProgressType", 
    "getSortKey", 
    "getTitleData", 
    "getTotal", 
    "setCurrent", 
    "setDescrData", 
    "setEarned", 
    "setIconKey", 
    "setProgressType", 
    "setSortKey", 
    "setTitleData", 
    "setTotal"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel"
  ]
}

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getCurrent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getDescrData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getEarned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getIconKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getProgressType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getTitleData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getTotal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setCurrent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setDescrData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setEarned

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setIconKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setProgressType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setSortKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setTitleData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setTotal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.PreformattedConditionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/preformatted_condition_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.QuestCardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getCurrentProgress", 
    "getDescription", 
    "getIconKey", 
    "getRewards", 
    "getRewardsType", 
    "getState", 
    "getTotalProgress", 
    "setCurrentProgress", 
    "setDescription", 
    "setIconKey", 
    "setRewards", 
    "setState", 
    "setTotalProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.shared.missions.packers.events.QuestCardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/quest_card_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.QuestCardModel.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/quest_card_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.QuestCardModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/quest_card_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.QuestCardModel.getIconKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/quest_card_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.QuestCardModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/quest_card_model.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.QuestCardModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/quest_card_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.QuestCardModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/quest_card_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.QuestCardModel.getTotalProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/quest_card_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.QuestCardModel.setCurrentProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/quest_card_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.QuestCardModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/quest_card_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.QuestCardModel.setIconKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/quest_card_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.QuestCardModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/quest_card_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.QuestCardModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/quest_card_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.QuestCardModel.setTotalProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.QuestCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/quest_card_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.WeeklyQuestModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getQuestNumber", 
    "setQuestNumber"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.widget.widget_quest_model.WidgetQuestModel"
  ]
}

### comp7.gui.shared.missions.packers.events.WeeklyQuestModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.WeeklyQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/weekly_quest_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.WeeklyQuestModel.getQuestNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.WeeklyQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/weekly_quest_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.WeeklyQuestModel.setQuestNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.shared.missions.packers.events.WeeklyQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/weekly_quest_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.findFirstConditionModel

- Kind: function
- Signature: (root)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "root"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.shared.missions.packers.events.getLastSeenQuestData

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/account_settings.py", 
    "first_line": 9, 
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

- comp7.gui.shared.missions.packers.events.BonusConditionPacker — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.BonusConditionPacker._convertConditionIntoPreFormattedCondition (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.BonusConditionPacker — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.BonusConditionPacker._pack (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.BonusConditionPacker — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.BonusConditionPacker.packWithPostBattleCondCheck (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.BonusConditionPacker — INHERITS → gui.shared.missions.packers.conditions.UIConditionPacker (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.CardState — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.Comp7TokenQuestPacker — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.Comp7TokenQuestPacker.getData (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.Comp7TokenQuestPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker._Comp7WeeklyQuestPacker__getQuestState (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker.getData (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker.pack (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestWidgetPacker — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestWidgetPacker.pack (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestWidgetPacker — INHERITS → comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.ConditionGroupModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.ConditionGroupModel._initialize (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.ConditionGroupModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.ConditionGroupModel.getItems (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.ConditionGroupModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.ConditionGroupModel.setItems (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.ConditionGroupModel — INHERITS → gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.missions.packers.events.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.missions.packers.events.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.missions.packers.events.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.missions.packers.events.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.missions.packers.events.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.missions.packers.events.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.missions.packers.events.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.missions.packers.events.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.missions.packers.events.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.missions.packers.events.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.missions.packers.events.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.missions.packers.events.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.missions.packers.events.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.missions.packers.events.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.missions.packers.events.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller — DECLARES_PROPERTY → comp7.gui.shared.missions.packers.events.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.shared.missions.packers.events.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.PT — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.PostBattleConditionPacker — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.PostBattleConditionPacker._convertConditionIntoPreFormattedCondition (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PostBattleConditionPacker — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.PostBattleConditionPacker._pack (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PostBattleConditionPacker — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.PostBattleConditionPacker.getPlayBattleCondition (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PostBattleConditionPacker — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.PostBattleConditionPacker.packDefaultCondition (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PostBattleConditionPacker — INHERITS → gui.shared.missions.packers.conditions.UIConditionPacker (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.PreformattedConditionModel._initialize (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getCurrent (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getDescrData (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getEarned (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getIconKey (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getProgressType (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getSortKey (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getTitleData (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.PreformattedConditionModel.getTotal (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setCurrent (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setDescrData (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setEarned (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setIconKey (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setProgressType (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setSortKey (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setTitleData (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.PreformattedConditionModel.setTotal (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.PreformattedConditionModel — INHERITS → gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.QuestCardModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.QuestCardModel._initialize (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.QuestCardModel.getCurrentProgress (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.QuestCardModel.getDescription (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.QuestCardModel.getIconKey (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.QuestCardModel.getRewards (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.QuestCardModel.getRewardsType (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.QuestCardModel.getState (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.QuestCardModel.getTotalProgress (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.QuestCardModel.setCurrentProgress (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.QuestCardModel.setDescription (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.QuestCardModel.setIconKey (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.QuestCardModel.setRewards (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.QuestCardModel.setState (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.QuestCardModel.setTotalProgress (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.QuestCardModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events.WeeklyQuestModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.WeeklyQuestModel._initialize (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.WeeklyQuestModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.WeeklyQuestModel.getQuestNumber (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.WeeklyQuestModel — DECLARES_METHOD → comp7.gui.shared.missions.packers.events.WeeklyQuestModel.setQuestNumber (Runtime class dictionary)
- comp7.gui.shared.missions.packers.events.WeeklyQuestModel — INHERITS → gui.impl.gen.view_models.views.lobby.user_missions.widget.widget_quest_model.WidgetQuestModel (Runtime class __bases__)
- comp7.gui.shared.missions.packers.events — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.shared.missions.packers.events — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:15Z | runtime_introspection | Read-only REPL inventory: 123 symbols and 123 relationships.
