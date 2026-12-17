# comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip runtime API

- Module: comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:19Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleQuestsDoneTooltip", 
    "BattleQuestsDoneTooltipModel", 
    "Comp7LightSeasonName", 
    "Comp7LightSeasonState", 
    "EventInfoModel", 
    "IComp7LightController", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "getServerUTCTime", 
    "round_py2_style_int", 
    "setSeasonInfo"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BattleQuestsDoneTooltip__comp7LightController", 
    "_BattleQuestsDoneTooltip__onPollServerTime", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_onStatusTick", 
    "_onStatusUpdated", 
    "_updateState", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip._BattleQuestsDoneTooltip__onPollServerTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/battle_quests_done_tooltip.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/battle_quests_done_tooltip.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/battle_quests_done_tooltip.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip._onStatusTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/battle_quests_done_tooltip.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip._onStatusUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/battle_quests_done_tooltip.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip._updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/battle_quests_done_tooltip.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getCountdown", 
    "getSeasonType", 
    "season", 
    "setCountdown"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/tooltips/battle_quests_done_tooltip_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel.getCountdown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/tooltips/battle_quests_done_tooltip_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel.getSeasonType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/tooltips/battle_quests_done_tooltip_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel.season

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel.setCountdown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/tooltips/battle_quests_done_tooltip_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.Comp7LightSeasonName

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

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.Comp7LightSeasonState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTIVE", 
    "DISABLED", 
    "END", 
    "ENDSOON", 
    "JUSTSTARTED", 
    "NOTSTARTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "NO_BONUS_COUNT", 
    "_getActiveDateTimeString", 
    "_getDailyProgressResetTimeUTC", 
    "_getDateTimeString", 
    "_getStatus", 
    "_getTillTimeString", 
    "_getWeeklyProgressResetTimeUTC", 
    "getDailyProgressResetTimeDelta", 
    "getTimerMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel._getActiveDateTimeString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel._getDailyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel._getDateTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timeValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel._getStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pCur"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel._getTillTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timeValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel._getWeeklyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel.getDailyProgressResetTimeDelta

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel.getTimerMsg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController", 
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
    "first_line": 4519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl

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

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl", 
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

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl", 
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

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl", 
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

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl", 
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

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl", 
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

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl", 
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

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl", 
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

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl", 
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

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl", 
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

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl", 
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

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl", 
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

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl", 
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

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl", 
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

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl", 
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

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings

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

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings", 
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

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings"
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.getServerUTCTime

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
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.setSeasonInfo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "model", 
      "modeController", 
      "seasonStateClazz", 
      "seasonNameClazz", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/comp7_core_helpers/comp7_core_model_helpers.py", 
    "first_line": 41, 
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

- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel.getCountdown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel.getSeasonType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel.setCountdown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel.season (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip._BattleQuestsDoneTooltip__onPollServerTime (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip._onStatusTick (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip._onStatusUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip._updateState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.BattleQuestsDoneTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.Comp7LightSeasonName — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.Comp7LightSeasonState — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel._getDateTimeString (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel._getStatus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel._getTillTimeString (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel.getTimerMsg (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.EventInfoModel — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings.flags (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings.model (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings.proxy (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.battle_quests_done_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:19Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 72 relationships.
