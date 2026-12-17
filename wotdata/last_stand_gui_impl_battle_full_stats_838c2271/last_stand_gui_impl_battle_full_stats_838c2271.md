# last_stand.gui.impl.battle.full_stats runtime API

- Module: last_stand.gui.impl.battle.full_stats
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:59:42Z
- Symbols: 144
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.battle.full_stats

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_TO_LEVEL", 
    "BATTLE_CTRL_ID", 
    "EventStats", 
    "ExtendedTextTooltip", 
    "FullEventStatsView", 
    "FullEventStatsWindow", 
    "FullStatsViewModel", 
    "IBattleSessionProvider", 
    "LSArenaPhasesComponent", 
    "LSTeamInfoStatsComponent", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowLayer", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "dependency", 
    "replaceNoneKwargsModel"
  ]
}

### last_stand.gui.impl.battle.full_stats.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.impl.battle.full_stats.EventStats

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

### last_stand.gui.impl.battle.full_stats.EventStats._EventStats__createTeamMember

- Kind: method
- Signature: (self, index, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats", 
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

### last_stand.gui.impl.battle.full_stats.EventStats._EventStats__onArenaPeriodChange

- Kind: method
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats", 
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

### last_stand.gui.impl.battle.full_stats.EventStats._EventStats__sortTeammates

- Kind: method
- Signature: (self, userVOs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats", 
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

### last_stand.gui.impl.battle.full_stats.EventStats._EventStats__updateStats

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats", 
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

### last_stand.gui.impl.battle.full_stats.EventStats._EventStats__updateStatsOnChangeParams

- Kind: method
- Signature: (self, *args, **kwars)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats", 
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

### last_stand.gui.impl.battle.full_stats.EventStats._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats", 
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

### last_stand.gui.impl.battle.full_stats.EventStats._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats", 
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

### last_stand.gui.impl.battle.full_stats.EventStats._onTeamLivesUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats", 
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

### last_stand.gui.impl.battle.full_stats.EventStats._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats", 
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

### last_stand.gui.impl.battle.full_stats.EventStats._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats", 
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

### last_stand.gui.impl.battle.full_stats.EventStats._updateColumns

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats", 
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

### last_stand.gui.impl.battle.full_stats.EventStats.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats", 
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

### last_stand.gui.impl.battle.full_stats.EventStats.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats", 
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

### last_stand.gui.impl.battle.full_stats.EventStats.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats", 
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

### last_stand.gui.impl.battle.full_stats.EventStats.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats", 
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

### last_stand.gui.impl.battle.full_stats.EventStats.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats", 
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

### last_stand.gui.impl.battle.full_stats.EventStats.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats", 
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

### last_stand.gui.impl.battle.full_stats.EventStats.vehicleStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats"
}

### last_stand.gui.impl.battle.full_stats.EventStats.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.EventStats"
}

### last_stand.gui.impl.battle.full_stats.ExtendedTextTooltip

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

### last_stand.gui.impl.battle.full_stats.ExtendedTextTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ExtendedTextTooltip", 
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

### last_stand.gui.impl.battle.full_stats.ExtendedTextTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.ExtendedTextTooltip"
}

### last_stand.gui.impl.battle.full_stats.FullEventStatsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_FIRST_PHASE", 
    "_FullEventStatsView__onPhaseChanged", 
    "_FullEventStatsView__updateHeader", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_sessionProvider", 
    "_subscribe", 
    "_unsubscribe", 
    "activePhase", 
    "arenaPhases", 
    "battleGUICtrl", 
    "createToolTipContent", 
    "getLayoutID", 
    "vehicleStats", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.battle.full_stats.FullEventStatsView._FullEventStatsView__onPhaseChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/battle/full_stats.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.FullEventStatsView._FullEventStatsView__updateHeader

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView", 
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

### last_stand.gui.impl.battle.full_stats.FullEventStatsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/battle/full_stats.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.battle.full_stats.FullEventStatsView._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/battle/full_stats.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.FullEventStatsView._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/battle/full_stats.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.FullEventStatsView.activePhase

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView"
}

### last_stand.gui.impl.battle.full_stats.FullEventStatsView.arenaPhases

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView"
}

### last_stand.gui.impl.battle.full_stats.FullEventStatsView.battleGUICtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView"
}

### last_stand.gui.impl.battle.full_stats.FullEventStatsView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/battle/full_stats.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.FullEventStatsView.getLayoutID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/battle/full_stats.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.FullEventStatsView.vehicleStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView"
}

### last_stand.gui.impl.battle.full_stats.FullEventStatsView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullEventStatsView"
}

### last_stand.gui.impl.battle.full_stats.FullEventStatsWindow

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

### last_stand.gui.impl.battle.full_stats.FullStatsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getDifficultyLevel", 
    "getMissionTask", 
    "getMissionTitle", 
    "setDifficultyLevel", 
    "setMissionTask", 
    "setMissionTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.battle.full_stats.FullStatsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullStatsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/full_stats_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.FullStatsViewModel.getDifficultyLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullStatsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/full_stats_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.FullStatsViewModel.getMissionTask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullStatsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/full_stats_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.FullStatsViewModel.getMissionTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullStatsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/full_stats_view_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.FullStatsViewModel.setDifficultyLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullStatsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/full_stats_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.FullStatsViewModel.setMissionTask

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullStatsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/full_stats_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.FullStatsViewModel.setMissionTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.FullStatsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/battle/full_stats_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider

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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.IBattleSessionProvider", 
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

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onBattleLoading", 
    "_setupEnvironment", 
    "cleanBCMarkers", 
    "getInstance", 
    "hideVehicleOnMinimap", 
    "isLastPhase", 
    "onCleanBCMarkersRequested", 
    "onDestroy", 
    "onHideVehicleOnMinimap", 
    "onPhaseChanged", 
    "onPhaseTimeChanged", 
    "set_activeEnvironment", 
    "set_activePhase", 
    "set_isBCMarkersCleanupEnabled", 
    "set_timeLeft"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent._onBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent._setupEnvironment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInstant"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.cleanBCMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.getInstance

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.hideVehicleOnMinimap

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.isLastPhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.set_activeEnvironment

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.set_activePhase

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.set_timeLeft

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent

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

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent", 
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

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getAssist

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent", 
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

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getBlocked

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent", 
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

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getDamage

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent", 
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

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getInstance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent", 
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

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getTeamHealth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent", 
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

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getTeamSouls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent", 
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

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent", 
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

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.set_assist

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent", 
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

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.set_blocked

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent", 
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

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.set_damage

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent", 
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

### last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.set_teamHealth

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent", 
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

### last_stand.gui.impl.battle.full_stats.ViewImpl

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

### last_stand.gui.impl.battle.full_stats.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl", 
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

### last_stand.gui.impl.battle.full_stats.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl", 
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

### last_stand.gui.impl.battle.full_stats.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl", 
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

### last_stand.gui.impl.battle.full_stats.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl", 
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

### last_stand.gui.impl.battle.full_stats.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl", 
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

### last_stand.gui.impl.battle.full_stats.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl", 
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

### last_stand.gui.impl.battle.full_stats.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl", 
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

### last_stand.gui.impl.battle.full_stats.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl", 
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

### last_stand.gui.impl.battle.full_stats.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl", 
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

### last_stand.gui.impl.battle.full_stats.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl", 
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

### last_stand.gui.impl.battle.full_stats.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl", 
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

### last_stand.gui.impl.battle.full_stats.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl", 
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

### last_stand.gui.impl.battle.full_stats.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl", 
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

### last_stand.gui.impl.battle.full_stats.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewImpl", 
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

### last_stand.gui.impl.battle.full_stats.ViewSettings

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

### last_stand.gui.impl.battle.full_stats.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewSettings", 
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

### last_stand.gui.impl.battle.full_stats.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewSettings"
}

### last_stand.gui.impl.battle.full_stats.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewSettings"
}

### last_stand.gui.impl.battle.full_stats.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewSettings"
}

### last_stand.gui.impl.battle.full_stats.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewSettings"
}

### last_stand.gui.impl.battle.full_stats.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.ViewSettings"
}

### last_stand.gui.impl.battle.full_stats.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.battle.full_stats.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### last_stand.gui.impl.battle.full_stats.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.WindowImpl"
}

### last_stand.gui.impl.battle.full_stats.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.full_stats.WindowImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.battle.full_stats.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.full_stats.WindowImpl"
}

### last_stand.gui.impl.battle.full_stats.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.battle.full_stats.replaceNoneKwargsModel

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.impl.battle.full_stats.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.EventStats._EventStats__createTeamMember (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.EventStats._EventStats__onArenaPeriodChange (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.EventStats._EventStats__sortTeammates (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.EventStats._EventStats__updateStats (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.EventStats._EventStats__updateStatsOnChangeParams (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.EventStats._initialize (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.EventStats._onLoading (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.EventStats._onTeamLivesUpdated (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.EventStats._subscribe (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.EventStats._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.EventStats._updateColumns (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.EventStats.addVehicleInfo (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.EventStats.invalidateArenaInfo (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.EventStats.invalidateVehicleStatus (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.EventStats.invalidateVehiclesStats (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.EventStats.updateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.EventStats.updateVehiclesStats (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.EventStats — DECLARES_PROPERTY → last_stand.gui.impl.battle.full_stats.EventStats.vehicleStats (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.EventStats — DECLARES_PROPERTY → last_stand.gui.impl.battle.full_stats.EventStats.viewModel (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.EventStats — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.EventStats — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.ExtendedTextTooltip — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ExtendedTextTooltip — DECLARES_PROPERTY → last_stand.gui.impl.battle.full_stats.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.ExtendedTextTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.FullEventStatsView._FullEventStatsView__onPhaseChanged (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.FullEventStatsView._FullEventStatsView__updateHeader (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.FullEventStatsView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.FullEventStatsView._subscribe (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.FullEventStatsView._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.FullEventStatsView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.FullEventStatsView.getLayoutID (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView — DECLARES_PROPERTY → last_stand.gui.impl.battle.full_stats.FullEventStatsView.activePhase (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView — DECLARES_PROPERTY → last_stand.gui.impl.battle.full_stats.FullEventStatsView.arenaPhases (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView — DECLARES_PROPERTY → last_stand.gui.impl.battle.full_stats.FullEventStatsView.battleGUICtrl (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView — DECLARES_PROPERTY → last_stand.gui.impl.battle.full_stats.FullEventStatsView.vehicleStats (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView — DECLARES_PROPERTY → last_stand.gui.impl.battle.full_stats.FullEventStatsView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.FullEventStatsView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.FullEventStatsWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.FullStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.FullStatsViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.FullStatsViewModel.getDifficultyLevel (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.FullStatsViewModel.getMissionTask (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.FullStatsViewModel.getMissionTitle (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.FullStatsViewModel.setDifficultyLevel (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.FullStatsViewModel.setMissionTask (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullStatsViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.FullStatsViewModel.setMissionTitle (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.FullStatsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.battle.full_stats.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSArenaPhasesComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent._getValue (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getAssist (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getBlocked (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getDamage (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getInstance (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getTeamHealth (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.getTeamSouls (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.set_assist (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.set_blocked (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.set_damage (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent.set_teamHealth (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.LSTeamInfoStatsComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.ViewImpl._finalize (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.ViewImpl._getPopOverLayer (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.ViewImpl._onLoading (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.ViewImpl.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.ViewImpl.createContextMenuContent (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.ViewImpl.createPopOver (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.ViewImpl.createPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.ViewImpl.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.ViewImpl.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.ViewSettings — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.ViewSettings.clear (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.battle.full_stats.ViewSettings.flags (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.battle.full_stats.ViewSettings.layoutID (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.battle.full_stats.ViewSettings.model (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.battle.full_stats.ViewSettings.proxy (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.battle.full_stats.ViewSettings.sharedLayoutID (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.WindowImpl._onClosed (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.WindowImpl._onDecoratorReady (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.WindowImpl._onMinimize (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.WindowImpl.cascade (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.WindowImpl.center (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.battle.full_stats.WindowImpl.move (Runtime class dictionary)
- last_stand.gui.impl.battle.full_stats.WindowImpl — DECLARES_PROPERTY → last_stand.gui.impl.battle.full_stats.WindowImpl.area (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.WindowImpl — DECLARES_PROPERTY → last_stand.gui.impl.battle.full_stats.WindowImpl.windowModel (Runtime property descriptor)
- last_stand.gui.impl.battle.full_stats.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.battle.full_stats — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- last_stand.gui.impl.battle.full_stats — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.impl.battle.full_stats — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:59:42Z | runtime_introspection | Read-only REPL inventory: 144 symbols and 149 relationships.
