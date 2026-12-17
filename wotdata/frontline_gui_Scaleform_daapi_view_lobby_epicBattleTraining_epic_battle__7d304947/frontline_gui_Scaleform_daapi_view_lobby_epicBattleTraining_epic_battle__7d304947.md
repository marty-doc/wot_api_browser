# frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room runtime API

- Module: frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:56Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ChannelCarouselEvent", 
    "EVENT_BUS_SCOPE", 
    "EpicBattleTrainingRoom", 
    "EpicBattleTrainingRoomMeta", 
    "EpicTrainingSettingsCtx", 
    "GroupAssignLegacyCtx", 
    "GroupSwapBetweenTeamLegacyCtx", 
    "GroupSwapInTeamLegacyCtx", 
    "ICONS_SIZES", 
    "LOG_DEBUG", 
    "MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES", 
    "PREBATTLE_ALIASES", 
    "PREBATTLE_ROSTER", 
    "PREBATTLE_TYPE", 
    "R", 
    "REQUEST_TYPE", 
    "SFViewLoadParams", 
    "SPECIAL_CLIENT_WINDOWS", 
    "SystemMessages", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "channel_num_gen", 
    "events", 
    "formatters", 
    "g_eventBus", 
    "g_eventDispatcher", 
    "getPlayersSortKey", 
    "int2roman", 
    "text_styles"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.ChannelCarouselEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLOSE_ALL_EXCEPT_CURRENT", 
    "CLOSE_BUTTON_CLICK", 
    "MINIMIZE_ALL_CHANNELS", 
    "ON_WINDOW_CHANGE_FOCUS", 
    "ON_WINDOW_CHANGE_OPEN_STATE", 
    "OPEN_BUTTON_CLICK"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_EpicBattleTrainingRoom__makeAccountsDataForLane", 
    "_EpicBattleTrainingRoom__updateWindowOpenState", 
    "_addListeners", 
    "_closeWindows", 
    "_dispose", 
    "_handleSetPrebattleCoolDown", 
    "_isObserverModeEnabled", 
    "_populate", 
    "_removeListeners", 
    "_showRosters", 
    "_updateTrainingRoom", 
    "onChangeTeamLane", 
    "onRostersChanged", 
    "onSwapTeamLane", 
    "showTrainingSettings"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._EpicBattleTrainingRoom__makeAccountsDataForLane

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "accounts", 
      "lane", 
      "rLabel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/epicBattleTraining/epic_battle_training_room.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._EpicBattleTrainingRoom__updateWindowOpenState

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/epicBattleTraining/epic_battle_training_room.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/epicBattleTraining/epic_battle_training_room.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._closeWindows

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/epicBattleTraining/epic_battle_training_room.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/epicBattleTraining/epic_battle_training_room.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._handleSetPrebattleCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/epicBattleTraining/epic_battle_training_room.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._isObserverModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/epicBattleTraining/epic_battle_training_room.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/epicBattleTraining/epic_battle_training_room.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/epicBattleTraining/epic_battle_training_room.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._showRosters

- Kind: method
- Signature: (self, entity, rosters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "rosters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/epicBattleTraining/epic_battle_training_room.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._updateTrainingRoom

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/epicBattleTraining/epic_battle_training_room.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom.onChangeTeamLane

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom", 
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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom.onRostersChanged

- Kind: method
- Signature: (self, entity, rosters, full)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "rosters", 
      "full"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/epicBattleTraining/epic_battle_training_room.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom.onSwapTeamLane

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom", 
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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom.showTrainingSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/epicBattleTraining/epic_battle_training_room.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoomMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onChangeTeamLane", 
    "onSwapTeamLane"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoomMeta.onChangeTeamLane

- Kind: method
- Signature: (self, accID, team, lane)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoomMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "accID", 
      "team", 
      "lane"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EpicBattleTrainingRoomMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoomMeta.onSwapTeamLane

- Kind: method
- Signature: (self, fromTeam, fromLane, toTeam, toLane)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoomMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "fromTeam", 
      "fromLane", 
      "toTeam", 
      "toLane"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EpicBattleTrainingRoomMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_EpicTrainingSettingsCtx__arenaTypeID", 
    "_EpicTrainingSettingsCtx__roundLen", 
    "areSettingsChanged", 
    "fetch", 
    "getArenaTypeID", 
    "getRoundLen", 
    "isArenaTypeIDChanged", 
    "isRoundLenChanged", 
    "setArenaTypeID", 
    "setRoundLen"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx.areSettingsChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx.fetch

- Kind: method
- Signature: (cls, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx.getArenaTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx.getRoundLen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx.isArenaTypeIDChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx.isRoundLenChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx.setArenaTypeID

- Kind: method
- Signature: (self, arenaTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx.setRoundLen

- Kind: method
- Signature: (self, roundLen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roundLen"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupAssignLegacyCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_GroupAssignLegacyCtx__group", 
    "_GroupAssignLegacyCtx__pID", 
    "_GroupAssignLegacyCtx__roster", 
    "getGroup", 
    "getPlayerID", 
    "getRequestType", 
    "getRoster"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupAssignLegacyCtx.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupAssignLegacyCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupAssignLegacyCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupAssignLegacyCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupAssignLegacyCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupAssignLegacyCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupAssignLegacyCtx.getRoster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupAssignLegacyCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapBetweenTeamLegacyCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_GroupSwapBetweenTeamLegacyCtx__lane", 
    "getGroup", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapBetweenTeamLegacyCtx.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapBetweenTeamLegacyCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapBetweenTeamLegacyCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapBetweenTeamLegacyCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapInTeamLegacyCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_GroupSwapInTeamLegacyCtx__fromLane", 
    "_GroupSwapInTeamLegacyCtx__roster", 
    "_GroupSwapInTeamLegacyCtx__toLane", 
    "getGroups", 
    "getRequestType", 
    "getRoster"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapInTeamLegacyCtx.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapInTeamLegacyCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapInTeamLegacyCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapInTeamLegacyCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapInTeamLegacyCtx.getRoster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapInTeamLegacyCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.ICONS_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "X110", 
    "X220", 
    "X232", 
    "X24", 
    "X32", 
    "X320", 
    "X48", 
    "X550", 
    "X80"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CHANNEL_CAROUSEL_ITEM_TYPE_MESSENGER", 
    "CHANNEL_CAROUSEL_ITEM_TYPE_PREBATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.PREBATTLE_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AUTO_INVITE_WINDOW_PY", 
    "BATTLE_SESSION_LIST_WINDOW_PY", 
    "BATTLE_SESSION_ROOM_WINDOW_PY", 
    "EPICBATTLE_LIST_VIEW_PY", 
    "EPIC_TRAINING_ROOM_VIEW_PY", 
    "EPIC_TRAINING_SETTINGS_WINDOW_PY", 
    "FALLOUT_SQUAD_VIEW_PY", 
    "FALLOUT_SQUAD_WINDOW_PY", 
    "PYTHON_ALIASES", 
    "SEND_INVITES_WINDOW_PY", 
    "TRAINING_ADDITIONAL_INFO_COMP7", 
    "TRAINING_LIST_VIEW_PY", 
    "TRAINING_ROOM_VIEW_PY", 
    "TRAINING_SETTINGS_WINDOW_PY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.PREBATTLE_ROSTER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "ASSIGNED", 
    "ASSIGNED_IN_TEAM1", 
    "ASSIGNED_IN_TEAM2", 
    "PREBATTLE_RANGES", 
    "UNASSIGNED", 
    "UNASSIGNED_IN_TEAM1", 
    "UNASSIGNED_IN_TEAM2", 
    "UNKNOWN", 
    "getRange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.PREBATTLE_ROSTER.getRange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.PREBATTLE_ROSTER", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "pbType", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.SFViewLoadParams"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.SPECIAL_CLIENT_WINDOWS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "EPIC_TRAINING_LIST", 
    "EPIC_TRAINING_ROOM", 
    "TRAINING_LIST", 
    "TRAINING_ROOM"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.adisp_process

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.g_eventDispatcher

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.getPlayersSortKey

- Kind: function
- Signature: (playerSortKeyType=1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "playerSortKeyType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/prb_control/items/prb_items.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.int2roman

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 105, 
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

- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.ChannelCarouselEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoomMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoomMeta.onChangeTeamLane (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoomMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoomMeta.onSwapTeamLane (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoomMeta — INHERITS → gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._EpicBattleTrainingRoom__makeAccountsDataForLane (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._EpicBattleTrainingRoom__updateWindowOpenState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._addListeners (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._closeWindows (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._handleSetPrebattleCoolDown (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._isObserverModeEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._removeListeners (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._showRosters (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom._updateTrainingRoom (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom.onChangeTeamLane (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom.onRostersChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom.onSwapTeamLane (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom.showTrainingSettings (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicBattleTrainingRoom — INHERITS → gui.Scaleform.daapi.view.meta.EpicBattleTrainingRoomMeta.EpicBattleTrainingRoomMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx.areSettingsChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx.fetch (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx.getArenaTypeID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx.getRoundLen (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx.isArenaTypeIDChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx.isRoundLenChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx.setArenaTypeID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx.setRoundLen (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.EpicTrainingSettingsCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupAssignLegacyCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupAssignLegacyCtx.getGroup (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupAssignLegacyCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupAssignLegacyCtx.getPlayerID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupAssignLegacyCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupAssignLegacyCtx.getRequestType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupAssignLegacyCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupAssignLegacyCtx.getRoster (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupAssignLegacyCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapBetweenTeamLegacyCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapBetweenTeamLegacyCtx.getGroup (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapBetweenTeamLegacyCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapBetweenTeamLegacyCtx.getRequestType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapBetweenTeamLegacyCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapInTeamLegacyCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapInTeamLegacyCtx.getGroups (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapInTeamLegacyCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapInTeamLegacyCtx.getRequestType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapInTeamLegacyCtx — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapInTeamLegacyCtx.getRoster (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.GroupSwapInTeamLegacyCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.ICONS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.PREBATTLE_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.PREBATTLE_ROSTER — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.PREBATTLE_ROSTER.getRange (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.PREBATTLE_ROSTER — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.SFViewLoadParams — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.SFViewLoadParams.uiImpl (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room.SPECIAL_CLIENT_WINDOWS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room — IMPORTS → gui.Scaleform.daapi.view.lobby.trainings.formatters (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room — IMPORTS → gui.shared.events (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room — IMPORTS → messenger.ext.channel_num_gen (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:56Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 58 relationships.
