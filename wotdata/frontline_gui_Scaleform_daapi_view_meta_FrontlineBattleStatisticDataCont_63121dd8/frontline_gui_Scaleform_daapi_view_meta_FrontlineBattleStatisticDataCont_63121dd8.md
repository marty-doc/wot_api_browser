# frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta runtime API

- Module: frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:59Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BattleStatisticsDataController", 
    "FrontlineBattleStatisticDataControllerMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "_BattleStatisticsDataController__canDisplayPMMission", 
    "_BattleStatisticsDataController__clearMissionConditionState", 
    "_BattleStatisticsDataController__clearTeamOverrides", 
    "_BattleStatisticsDataController__doFullQuestUIUpdate", 
    "_BattleStatisticsDataController__getCurrentPlayerVehicleCmpDescr", 
    "_BattleStatisticsDataController__getStatusData", 
    "_BattleStatisticsDataController__getTeamOverrides", 
    "_BattleStatisticsDataController__isEnemyTeam", 
    "_BattleStatisticsDataController__onFullConditionsUpdate", 
    "_BattleStatisticsDataController__onHeaderProgressesUpdate", 
    "_BattleStatisticsDataController__onQuestProgressUpdate", 
    "_BattleStatisticsDataController__onSettingsChanged", 
    "_BattleStatisticsDataController__onVOIPChannelStateToggled", 
    "_BattleStatisticsDataController__onVehicleStateUpdated", 
    "_BattleStatisticsDataController__setArenaDescription", 
    "_BattleStatisticsDataController__setPersonalStatus", 
    "_BattleStatisticsDataController__updatePersonalPrebattleID", 
    "_BattleStatisticsDataController__updateQuestStatus", 
    "_BattleStatisticsDataController__updateSquadRestrictions", 
    "_createExchangeBroker", 
    "_createExchangeCollector", 
    "_dispose", 
    "_getArenaWinTextShort", 
    "_populate", 
    "addVehicleInfo", 
    "getControllerID", 
    "getStatsCollector", 
    "invalidateArenaInfo", 
    "invalidateInvitationsStatuses", 
    "invalidatePlayerStatus", 
    "invalidateUserTags", 
    "invalidateUsersTags", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "lobbyContext", 
    "sessionProvider", 
    "settingsCore", 
    "startControl", 
    "stopControl", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattleStatisticDataControllerMeta.BattleStatisticDataControllerMeta", 
    "gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__canDisplayPMMission

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 710, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__clearMissionConditionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__clearTeamOverrides

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__doFullQuestUIUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__getCurrentPlayerVehicleCmpDescr

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__getStatusData

- Kind: method
- Signature: (self, selectedQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedQuest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__getTeamOverrides

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__isEnemyTeam

- Kind: method
- Signature: (self, arenaDP, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaDP", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onFullConditionsUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 664, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onHeaderProgressesUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onQuestProgressUpdate

- Kind: method
- Signature: (self, progressID, conditionVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "progressID", 
      "conditionVO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onVOIPChannelStateToggled

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__setArenaDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__setPersonalStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__updatePersonalPrebattleID

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__updateQuestStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "progressID", 
      "conditionVO"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__updateSquadRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._createExchangeBroker

- Kind: method
- Signature: (self, exchangeCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exchangeCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._createExchangeCollector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._getArenaWinTextShort

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.getStatsCollector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateInvitationsStatuses

- Kind: method
- Signature: (self, vos, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vos", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateUserTags

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateUsersTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chatCommands", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/stats_ctrl.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setEpicVehiclesStatsS", 
    "as_updateEpicPlayerStatsS", 
    "as_updateEpicVehiclesStatsS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta.as_setEpicVehiclesStatsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleStatisticDataControllerMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta.as_updateEpicPlayerStatsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleStatisticDataControllerMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta.as_updateEpicVehiclesStatsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleStatisticDataControllerMeta.py", 
    "first_line": 27, 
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

- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__canDisplayPMMission (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__clearMissionConditionState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__clearTeamOverrides (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__doFullQuestUIUpdate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__getCurrentPlayerVehicleCmpDescr (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__getStatusData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__getTeamOverrides (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__isEnemyTeam (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onFullConditionsUpdate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onHeaderProgressesUpdate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onQuestProgressUpdate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onSettingsChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onVOIPChannelStateToggled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__onVehicleStateUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__setArenaDescription (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__setPersonalStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__updatePersonalPrebattleID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__updateQuestStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._BattleStatisticsDataController__updateSquadRestrictions (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._createExchangeBroker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._createExchangeCollector (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._getArenaWinTextShort (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.addVehicleInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.getControllerID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.getStatsCollector (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateArenaInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateInvitationsStatuses (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidatePlayerStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateUserTags (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateUsersTags (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateVehicleStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateVehiclesInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.invalidateVehiclesStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.startControl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.stopControl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.updatePriorityChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.updateTriggeredChatCommands (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.updateVehiclesInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController.updateVehiclesStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — INHERITS → gui.Scaleform.daapi.view.meta.BattleStatisticDataControllerMeta.BattleStatisticDataControllerMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.BattleStatisticsDataController — INHERITS → gui.battle_control.arena_info.interfaces.IVehiclesAndPersonalInvitationsController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta.as_setEpicVehiclesStatsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta.as_updateEpicPlayerStatsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta.as_updateEpicVehiclesStatsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:59Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 47 relationships.
