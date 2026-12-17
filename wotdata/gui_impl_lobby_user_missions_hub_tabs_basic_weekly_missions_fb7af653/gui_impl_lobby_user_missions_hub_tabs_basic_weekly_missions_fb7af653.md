# gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions runtime API

- Module: gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:27Z
- Symbols: 213
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "AcyclicNotifier", 
    "AdditionalRewardsTooltip", 
    "AdditionalRewardsTooltipModel", 
    "BackportTooltipWindow", 
    "Configs", 
    "Cumulativable", 
    "ExtendedTextTooltip", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "R", 
    "SystemMessages", 
    "TooltipData", 
    "ViewComponent", 
    "WeeklyMissions", 
    "WeeklyMissionsModel", 
    "WeeklyQuestUIDataPacker", 
    "absolute_import", 
    "addSpecialConditions", 
    "args2params", 
    "datetime", 
    "decorators", 
    "dependency", 
    "findFirstConditionModel", 
    "getWeeklyMissionsBonusPacker", 
    "getWeeklyRerollTimeout", 
    "markQuestProgressAsViewed", 
    "packQuestBonusModel", 
    "packQuestBonusModelAndTooltipData", 
    "sys", 
    "time_utils", 
    "typing", 
    "viewvalues", 
    "visitEventsGUI", 
    "weeklyBonusSortKey", 
    "weekly_quests"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AcyclicNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_onNotification"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.SimpleNotifier"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AcyclicNotifier._onNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AcyclicNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip._fillBonusesArray

- Kind: method
- Signature: (bonusModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonusModels", 
      "array"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip._getHeader

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip._getHeaderCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip._getHeaderWithCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "packedBonuses", 
      "showCount"
    ], 
    "code_flags": 79, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getBonus", 
    "getBonusType", 
    "getDescription", 
    "getDescriptionCount", 
    "getHeaderCount", 
    "getHeaderText", 
    "setBonus", 
    "setDescription", 
    "setDescriptionCount", 
    "setHeaderCount", 
    "setHeaderText"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getBonusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getDescriptionCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getHeaderCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getHeaderText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.setBonus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.setDescriptionCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.setHeaderCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.setHeaderText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_Cumulativable__getCurrentBattleProgDiff", 
    "_Cumulativable__getProgDiff", 
    "_Cumulativable__isProgressCompleted", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_parseProgress", 
    "getBonusData", 
    "getKey", 
    "getProgressPerGroup", 
    "getTotalValue", 
    "getUserString"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable._Cumulativable__getCurrentBattleProgDiff

- Kind: method
- Signature: (self, curProg, prevProg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "curProg", 
      "prevProg"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable._Cumulativable__getProgDiff

- Kind: method
- Signature: (self, curProg, prevProg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "curProg", 
      "prevProg"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable._Cumulativable__isProgressCompleted

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable._parseProgress

- Kind: method
- Signature: (self, curProgData, prevProgData, isCurrentProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "curProgData", 
      "prevProgData", 
      "isCurrentProgress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable.getBonusData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable.getKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable.getProgressPerGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "curProgData", 
      "prevProgData", 
      "isCurrentProgress"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable.getTotalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable.getUserString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/conditions.py", 
    "first_line": 1373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ExtendedTextTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ExtendedTextTooltip__stringifyKwargs", 
    "_ExtendedTextTooltip__text", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ExtendedTextTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ExtendedTextTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/tooltips/extended_text_tooltip.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ExtendedTextTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ExtendedTextTooltip"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache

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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext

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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_WeeklyMissions__createWeeklyMissionModel", 
    "_WeeklyMissions__fillWeeklyMissions", 
    "_WeeklyMissions__getCountdown", 
    "_WeeklyMissions__getCountdownF", 
    "_WeeklyMissions__getProgressFromQuest", 
    "_WeeklyMissions__getQuestData", 
    "_WeeklyMissions__getRerollCountdown", 
    "_WeeklyMissions__onReRoll", 
    "_WeeklyMissions__onSyncCompleted", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_firstWeekDay", 
    "_getEvents", 
    "_getTooltipData", 
    "_markQuestsAsVisited", 
    "_onLoading", 
    "_onRerollTimerEnd", 
    "_onServerSettingsChanged", 
    "_setRerollInProgress", 
    "_updateCountdownsUntilNextReroll", 
    "_updateModel", 
    "createToolTip", 
    "createToolTipContent", 
    "eventsCache", 
    "itemsCache", 
    "lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__createWeeklyMissionModel

- Kind: method
- Signature: (self, weeklyQuest, questInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "weeklyQuest", 
      "questInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/weekly_missions.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__fillWeeklyMissions

- Kind: method
- Signature: (self, viewModel, questData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "questData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/weekly_missions.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__getCountdown

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/weekly_missions.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__getCountdownF

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/weekly_missions.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__getProgressFromQuest

- Kind: method
- Signature: (self, quest, conditionModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "quest", 
      "conditionModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/weekly_missions.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__getQuestData

- Kind: method
- Signature: (self, weeklyQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "weeklyQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/weekly_missions.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__getRerollCountdown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/weekly_missions.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__onReRoll

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/weekly_missions.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/weekly_missions.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._firstWeekDay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/weekly_missions.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/weekly_missions.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._markQuestsAsVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/weekly_missions.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._onLoading

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/weekly_missions.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._onRerollTimerEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/weekly_missions.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._onServerSettingsChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/weekly_missions.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._setRerollInProgress

- Kind: method
- Signature: (self, model, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "questId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/weekly_missions.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._updateCountdownsUntilNextReroll

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/weekly_missions.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/weekly_missions.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/weekly_missions.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/weekly_missions.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getMissionsList", 
    "getMissionsListType", 
    "getUpdateWeekDay", 
    "onReroll", 
    "setMissionsList", 
    "setUpdateWeekDay"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/weekly_missions_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel.getMissionsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/weekly_missions_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel.getMissionsListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/weekly_missions_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel.getUpdateWeekDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/weekly_missions_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel.setMissionsList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/weekly_missions_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel.setUpdateWeekDay

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/weekly_missions_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyQuestUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "eventsCache", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.BattleQuestUIDataPacker"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyQuestUIDataPacker.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.addSpecialConditions

- Kind: function
- Signature: (model, commonCondition, specialConditionIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "model", 
      "commonCondition", 
      "specialConditionIds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/utils.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

datetime(year, month, day[, hour[, minute[, second[, microsecond[,tzinfo]]]]])

The year, month and day arguments are required. tzinfo may be None, or an
instance of a tzinfo subclass. The remaining arguments may be ints or longs.


Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "astimezone", 
    "combine", 
    "ctime", 
    "date", 
    "dst", 
    "fromtimestamp", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "now", 
    "replace", 
    "resolution", 
    "second", 
    "strptime", 
    "time", 
    "timetuple", 
    "timetz", 
    "tzinfo", 
    "tzname", 
    "utcfromtimestamp", 
    "utcnow", 
    "utcoffset", 
    "utctimetuple"
  ], 
  "bases": [
    "datetime.date"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.findFirstConditionModel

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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.getWeeklyMissionsBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.getWeeklyRerollTimeout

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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.markQuestProgressAsViewed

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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.packQuestBonusModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "quest", 
      "packer", 
      "array", 
      "sortKey"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.packQuestBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "packer", 
      "array", 
      "quest", 
      "tooltipData", 
      "questBonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.viewvalues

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

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.visitEventsGUI

- Kind: function
- Signature: (events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "events"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/settings.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.weeklyBonusSortKey

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 77, 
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

- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AcyclicNotifier — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AcyclicNotifier._onNotification (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AcyclicNotifier — INHERITS → gui.shared.utils.scheduled_notifications.SimpleNotifier (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getBonusType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getDescriptionCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getHeaderCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.getHeaderText (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.setBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.setDescriptionCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.setHeaderCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel.setHeaderText (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.AdditionalRewardsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable._Cumulativable__getCurrentBattleProgDiff (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable._Cumulativable__getProgDiff (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable._Cumulativable__isProgressCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable._parseProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable.getBonusData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable.getKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable.getProgressPerGroup (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable.getTotalValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable.getUserString (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.Cumulativable — INHERITS → gui.server_events.conditions._Condition (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ExtendedTextTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ExtendedTextTooltip — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ExtendedTextTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel.getMissionsList (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel.getMissionsListType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel.getUpdateWeekDay (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel.setMissionsList (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel.setUpdateWeekDay (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissionsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__createWeeklyMissionModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__fillWeeklyMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__getCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__getCountdownF (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__getProgressFromQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__getQuestData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__getRerollCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__onReRoll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._WeeklyMissions__onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._getTooltipData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._markQuestsAsVisited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._onRerollTimerEnd (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._setRerollInProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._updateCountdownsUntilNextReroll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions._firstWeekDay (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyMissions — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyQuestUIDataPacker — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyQuestUIDataPacker.pack (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.WeeklyQuestUIDataPacker — INHERITS → gui.shared.missions.packers.events.BattleQuestUIDataPacker (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions.datetime — INHERITS → datetime.date (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions — IMPORTS → gui.server_events.weekly_quests (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions — IMPORTS → sys (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.weekly_missions — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:27Z | runtime_introspection | Read-only REPL inventory: 213 symbols and 208 relationships.
