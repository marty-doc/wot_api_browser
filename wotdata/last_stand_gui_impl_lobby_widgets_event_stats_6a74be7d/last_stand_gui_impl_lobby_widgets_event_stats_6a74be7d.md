# last_stand.gui.impl.lobby.widgets.event_stats runtime API

- Module: last_stand.gui.impl.lobby.widgets.event_stats
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:17Z
- Symbols: 141
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.widgets.event_stats

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "ColumnEnum", 
    "EventStats", 
    "EventStatsTeamMemberModel", 
    "EventStatsViewModel", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "LSTeamInfoStatsComponent", 
    "R", 
    "TeamMemberBanType", 
    "VEHICLE_BATTLE_TYPES_ORDER_INDICES", 
    "VEHICLE_TAGS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "logging", 
    "replaceNoneKwargsModel", 
    "toUpper"
  ]
}

### last_stand.gui.impl.lobby.widgets.event_stats.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### last_stand.gui.impl.lobby.widgets.event_stats.ColumnEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ASSIST", 
    "BLOCKED", 
    "DAMAGE", 
    "KEYS", 
    "KILLS", 
    "PLACE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_EventStats__createTeamMember", 
    "_EventStats__onArenaPeriodChange", 
    "_EventStats__sortTeammates", 
    "_EventStats__updateStats", 
    "_EventStats__updateStatsOnChangeParams", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "_onLoading", 
    "_onTeamLivesUpdated", 
    "_subscribe", 
    "_unsubscribe", 
    "_updateColumns", 
    "addVehicleInfo", 
    "invalidateArenaInfo", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesStats", 
    "sessionProvider", 
    "updateVehiclesInfo", 
    "updateVehiclesStats", 
    "vehicleStats", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._EventStats__createTeamMember

- Kind: method
- Signature: (self, index, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/event_stats.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._EventStats__onArenaPeriodChange

- Kind: method
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "period", 
      "periodEndTime", 
      "periodLength", 
      "periodAdditionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/event_stats.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._EventStats__sortTeammates

- Kind: method
- Signature: (self, userVOs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userVOs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/event_stats.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._EventStats__updateStats

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._EventStats__updateStatsOnChangeParams

- Kind: method
- Signature: (self, *args, **kwars)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/event_stats.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/event_stats.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/event_stats.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._onTeamLivesUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/event_stats.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/event_stats.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/event_stats.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats._updateColumns

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/event_stats.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/event_stats.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "flags", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/event_stats.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/event_stats.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/event_stats.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/event_stats.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats.vehicleStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats"
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStats.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStats"
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIsBlacklisted", 
    "getIsFriendRequestSent", 
    "getIsInFriendList", 
    "getIsPlatoonRequestCanMade", 
    "getIsPlatoonRequestInSquad", 
    "getIsPlatoonRequestSent", 
    "setIsBlacklisted", 
    "setIsFriendRequestSent", 
    "setIsInFriendList", 
    "setIsPlatoonRequestCanMade", 
    "setIsPlatoonRequestInSquad", 
    "setIsPlatoonRequestSent"
  ], 
  "bases": [
    "last_stand.gui.impl.gen.view_models.views.common.base_team_member_model.BaseTeamMemberModel"
  ]
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_team_member_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsBlacklisted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_team_member_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsFriendRequestSent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_team_member_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsInFriendList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_team_member_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsPlatoonRequestCanMade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_team_member_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsPlatoonRequestInSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_team_member_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsPlatoonRequestSent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_team_member_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsBlacklisted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_team_member_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsFriendRequestSent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_team_member_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsInFriendList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_team_member_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsPlatoonRequestCanMade

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_team_member_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsPlatoonRequestInSquad

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_team_member_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsPlatoonRequestSent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_team_member_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "columnSettings", 
    "getClientArenaIdx", 
    "getColumnSettingsType", 
    "getContextMenuPlayerId", 
    "getTeam", 
    "getTeamType", 
    "onPlayerClick", 
    "onRemoveFromBlacklist", 
    "onSendFriendRequest", 
    "onSendPlatoonInvitation", 
    "setClientArenaIdx", 
    "setContextMenuPlayerId", 
    "setTeam"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_view_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.columnSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel"
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.getClientArenaIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_view_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.getColumnSettingsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_view_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.getContextMenuPlayerId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_view_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.getTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.getTeamType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_view_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.setClientArenaIdx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_view_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.setContextMenuPlayerId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_view_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.setTeam

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/event_stats_view_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "addVehicleInfo", 
    "getCtrlScope", 
    "invalidateArenaInfo", 
    "invalidateFogOfWarEnabledFlag", 
    "invalidateFogOfWarHiddenVehiclesFlag", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IContactsController"
  ]
}

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "flags", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "flags", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "chatCommand", 
      "durationMS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chatCommands", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider"
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_getValue", 
    "getAssist", 
    "getBlocked", 
    "getDamage", 
    "getInstance", 
    "getTeamHealth", 
    "getTeamSouls", 
    "onDestroy", 
    "set_assist", 
    "set_blocked", 
    "set_damage", 
    "set_teamHealth"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "data", 
      "vehicleID", 
      "default"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "0"
    ], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getAssist

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getBlocked

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getDamage

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getInstance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getTeamHealth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getTeamSouls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.set_assist

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.set_blocked

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.set_damage

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.set_teamHealth

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.TeamMemberBanType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BANNED", 
    "NOTBANNED", 
    "WARNED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.impl.lobby.widgets.event_stats.VEHICLE_TAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl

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

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl", 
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

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl", 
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

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl", 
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

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl", 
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

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl", 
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

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl", 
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

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl", 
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

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl", 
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

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl", 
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

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl", 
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

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl", 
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

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl", 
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

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl", 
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

### last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl", 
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

### last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings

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

### last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings", 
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

### last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings"
}

### last_stand.gui.impl.lobby.widgets.event_stats._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### last_stand.gui.impl.lobby.widgets.event_stats.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### last_stand.gui.impl.lobby.widgets.event_stats.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.widgets.event_stats.toUpper

- Kind: function
- Signature: (string)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "string"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 342, 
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

- last_stand.gui.impl.lobby.widgets.event_stats.ColumnEnum — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsBlacklisted (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsFriendRequestSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsInFriendList (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsPlatoonRequestCanMade (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsPlatoonRequestInSquad (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.getIsPlatoonRequestSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsBlacklisted (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsFriendRequestSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsInFriendList (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsPlatoonRequestCanMade (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsPlatoonRequestInSquad (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel.setIsPlatoonRequestSent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsTeamMemberModel — INHERITS → last_stand.gui.impl.gen.view_models.views.common.base_team_member_model.BaseTeamMemberModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.getClientArenaIdx (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.getColumnSettingsType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.getContextMenuPlayerId (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.getTeam (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.getTeamType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.setClientArenaIdx (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.setContextMenuPlayerId (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.setTeam (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel.columnSettings (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStatsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStats._EventStats__createTeamMember (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStats._EventStats__onArenaPeriodChange (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStats._EventStats__sortTeammates (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStats._EventStats__updateStats (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStats._EventStats__updateStatsOnChangeParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStats._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStats._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStats._onTeamLivesUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStats._subscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStats._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStats._updateColumns (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStats.addVehicleInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStats.invalidateArenaInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStats.invalidateVehicleStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStats.invalidateVehiclesStats (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStats.updateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.EventStats.updateVehiclesStats (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.event_stats.EventStats.vehicleStats (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.event_stats.EventStats.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.EventStats — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent._getValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getAssist (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getBlocked (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getDamage (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getInstance (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getTeamHealth (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.getTeamSouls (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.set_assist (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.set_blocked (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.set_damage (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent.set_teamHealth (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.LSTeamInfoStatsComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.TeamMemberBanType — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.VEHICLE_TAGS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewFlags — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.ViewFlags.getViewType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._getPopOverLayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createContextMenuContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createPopOver (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.flags (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.layoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.model (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.proxy (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings.sharedLayoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.event_stats.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.event_stats — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- last_stand.gui.impl.lobby.widgets.event_stats — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- last_stand.gui.impl.lobby.widgets.event_stats — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.widgets.event_stats — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:17Z | runtime_introspection | Read-only REPL inventory: 141 symbols and 143 relationships.
