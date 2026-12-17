# gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item runtime API

- Module: gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:13Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DailyMissionItemPacker", 
    "DailyQuestMissionItem", 
    "EventInfoModel", 
    "MissionItem", 
    "PremiumDailyQuestMissionItem", 
    "TYPE_CHECKING", 
    "WeeklyMissionItemPacker", 
    "WeeklyQuestMissionItem", 
    "absolute_import", 
    "getDailyMissionsBonusPacker", 
    "getWeeklyMissionsBonusPacker", 
    "weeklyBonusSortKey"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyMissionItemPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getFirstConditionModelFromQuestModel", 
    "packSpecificMissionItem"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyMissionItemPacker._getFirstConditionModelFromQuestModel

- Kind: method
- Signature: (self, dailyQuestModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyMissionItemPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dailyQuestModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/utils.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyMissionItemPacker.packSpecificMissionItem

- Kind: method
- Signature: (self, model, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyMissionItemPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/utils.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_TYPE", 
    "countdown", 
    "difficulty", 
    "getAnimationId", 
    "getBonusPacker", 
    "getMissionPacker", 
    "getRewardsSortKey", 
    "setItemType"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.countdown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.getAnimationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.getBonusPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.getMissionPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.getRewardsSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.setItemType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel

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

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getActiveDateTimeString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getDailyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getDateTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getTillTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getWeeklyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel.getDailyProgressResetTimeDelta

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel.getTimerMsg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_isCompleted", 
    "_rawData", 
    "countdown", 
    "getAnimationId", 
    "getBonusPacker", 
    "getMissionPacker", 
    "getRewardsSortKey", 
    "isCompleted", 
    "itemId", 
    "itemType", 
    "rawData", 
    "secondaryKey", 
    "weight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.countdown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.getAnimationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.getBonusPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.getMissionPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.getRewardsSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.isCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.rawData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_TYPE", 
    "getAnimationId", 
    "getBonusPacker", 
    "getMissionPacker", 
    "getRewardsSortKey"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem.getAnimationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem.getBonusPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem.getMissionPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem.getRewardsSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyMissionItemPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getFirstConditionModelFromQuestModel", 
    "packSpecificMissionItem"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyMissionItemPacker._getFirstConditionModelFromQuestModel

- Kind: method
- Signature: (self, dailyQuestModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyMissionItemPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dailyQuestModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/utils.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyMissionItemPacker.packSpecificMissionItem

- Kind: method
- Signature: (self, model, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyMissionItemPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/utils.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_TYPE", 
    "_commonConditionId", 
    "_questId", 
    "_specialConditionIds", 
    "commonConditionId", 
    "getAnimationId", 
    "getBonusPacker", 
    "getMissionPacker", 
    "getRewardsSortKey", 
    "specialConditionIds"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.commonConditionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.getAnimationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.getBonusPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.getMissionPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.getRewardsSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.specialConditionIds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.getDailyMissionsBonusPacker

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
    "first_line": 1510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.getWeeklyMissionsBonusPacker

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

### gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.weeklyBonusSortKey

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

- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyMissionItemPacker — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyMissionItemPacker._getFirstConditionModelFromQuestModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyMissionItemPacker — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyMissionItemPacker.packSpecificMissionItem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyMissionItemPacker — INHERITS → gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.getAnimationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.getMissionPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.setItemType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem.countdown (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.DailyQuestMissionItem — INHERITS → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getDateTimeString (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getStatus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getTillTimeString (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel.getTimerMsg (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.EventInfoModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.getAnimationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.getMissionPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.countdown (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.isCompleted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem.rawData (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem.getAnimationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem.getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem.getMissionPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem.getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.PremiumDailyQuestMissionItem — INHERITS → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyMissionItemPacker — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyMissionItemPacker._getFirstConditionModelFromQuestModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyMissionItemPacker — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyMissionItemPacker.packSpecificMissionItem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyMissionItemPacker — INHERITS → gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.getAnimationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.getMissionPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.commonConditionId (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem.specialConditionIds (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.WeeklyQuestMissionItem — INHERITS → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:13Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 42 relationships.
