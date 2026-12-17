# gui.Scaleform.daapi.view.battle.classic.players_panel runtime API

- Module: gui.Scaleform.daapi.view.battle.classic.players_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:34Z
- Symbols: 115
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.classic.players_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "GAME", 
    "IAbstractPeriodView", 
    "IBattleCommunicationsSettings", 
    "IBattleFieldListener", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "LOG_ERROR", 
    "PLAYERS_PANEL_STATE", 
    "PLAYER_PANEL_SETTINGS_TO_HP_STATE", 
    "PlayerPanelStateSetting", 
    "PlayersPanel", 
    "PlayersPanelMeta", 
    "VehicleHPInPlayersPanelSetting", 
    "_PLAYERS_PANEL_STATE_RANGE", 
    "absolute_import", 
    "avatar_getter", 
    "convertSettingToFeatures", 
    "dependency", 
    "events", 
    "normalizeHealthPercent"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle.classic.players_panel.GAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "hideCountdown", 
    "hideTotalTime", 
    "setAdditionalInfo", 
    "setCountdown", 
    "setPeriod", 
    "setState", 
    "setTotalTime", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.hideCountdown

- Kind: method
- Signature: (self, state, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "speed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.hideTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.setAdditionalInfo

- Kind: method
- Signature: (self, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "totalTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.updateBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "fini", 
    "init", 
    "isEnabled", 
    "onChanged", 
    "showBaseMarkers", 
    "showCalloutMessages", 
    "showCommendationsFeedbackOnReceive", 
    "showInPlayerList", 
    "showLocationMarkers", 
    "showStickyMarkers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showBaseMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showCalloutMessages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showInPlayerList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showLocationMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showStickyMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "updateDeadVehicles", 
    "updateTeamHealth", 
    "updateVehicleHealth"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener.updateDeadVehicles

- Kind: method
- Signature: (self, aliveAllies, deadAllies, aliveEnemies, deadEnemies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "aliveAllies", 
      "deadAllies", 
      "aliveEnemies", 
      "deadEnemies"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener.updateTeamHealth

- Kind: method
- Signature: (self, alliesHP, enemiesHP, totalAlliesHP, totalEnemiesHP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "alliesHP", 
      "enemiesHP", 
      "totalAlliesHP", 
      "totalEnemiesHP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener.updateVehicleHealth

- Kind: method
- Signature: (self, vehicleID, newHealth, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newHealth", 
      "maxHealth"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_field_ctrl.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PLAYERS_PANEL_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "ALWAYS_SHOW_HP", 
    "BASE_STATES", 
    "BASE_STATES_NO_BADGES", 
    "EPIC_RANDOM_SINGLE_COLUMN_MEDIUM_PLAYER", 
    "EPIC_RANDOM_SINGLE_COLUMN_MEDIUM_TANK", 
    "EPIC_RANDOM_THREE_COLUMN_BUTTON", 
    "EPIC_RANDOM_THREE_COLUMN_HIDDEN", 
    "EPIC_RANDOM_THREE_COLUMN_MEDIUM_PLAYER", 
    "EPIC_RANDOM_THREE_COLUMN_MEDIUM_PLAYER_SECOND_FOCUS", 
    "EPIC_RANDOM_THREE_COLUMN_MEDIUM_PLAYER_THIRD_FOCUS", 
    "EPIC_RANDOM_THREE_COLUMN_MEDIUM_TANK", 
    "EPIC_RANDOM_THREE_COLUMN_MEDIUM_TANK_SECOND_FOCUS", 
    "EPIC_RANDOM_THREE_COLUMN_MEDIUM_TANK_THIRD_FOCUS", 
    "EPIC_RANDOM_THREE_COLUMN_SHORT", 
    "EPIC_RANDOM_THREE_COLUMN_SHORT_SECOND_FOCUS", 
    "EPIC_RANDOM_THREE_COLUMN_SHORT_THIRD_FOCUS", 
    "EXTENDED_STATES", 
    "FULL", 
    "FULL_NO_BADGES", 
    "HIDDEN", 
    "LONG", 
    "LONG_NO_BADGES", 
    "MEDIUM", 
    "MEDIUM_NO_BADGES", 
    "NEVER_SHOW_HP", 
    "NONE", 
    "SHORT", 
    "SHORT_NO_BADGES", 
    "SHOW_HP_ON_ALT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayerPanelStateSetting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "read", 
    "settingsCore", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayerPanelStateSetting.read

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayerPanelStateSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayerPanelStateSetting.write

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayerPanelStateSetting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_PlayersPanel__onBattleCommunicationSettingsChanged", 
    "_PlayersPanel__onSettingsChanged", 
    "_PlayersPanel__setMode", 
    "_dispose", 
    "_handleNextMode", 
    "_handleShowExtendedInfo", 
    "_populate", 
    "battleCommunications", 
    "guiSessionProvider", 
    "setInitialMode", 
    "setLargeMode", 
    "settingsCore", 
    "switchToOtherPlayer", 
    "tryToSetPanelModeByMouse", 
    "updateVehicleHealth"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener", 
    "gui.Scaleform.daapi.view.meta.PlayersPanelMeta.PlayersPanelMeta", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._PlayersPanel__onBattleCommunicationSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._PlayersPanel__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._PlayersPanel__setMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._handleNextMode

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._handleShowExtendedInfo

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel.setInitialMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel.setLargeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel.switchToOtherPlayer

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel.tryToSetPanelModeByMouse

- Kind: method
- Signature: (self, panelMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "panelMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel.updateVehicleHealth

- Kind: method
- Signature: (self, vehicleID, newHealth, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newHealth", 
      "maxHealth"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setChatCommandsVisibilityS", 
    "as_setOverrideExInfoS", 
    "as_setPanelHPBarVisibilityStateS", 
    "as_setPanelModeS", 
    "as_setPlayerHPS", 
    "switchToOtherPlayer", 
    "tryToSetPanelModeByMouse"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.as_setChatCommandsVisibilityS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PlayersPanelMeta.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.as_setOverrideExInfoS

- Kind: method
- Signature: (self, exOverrideInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exOverrideInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PlayersPanelMeta.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.as_setPanelHPBarVisibilityStateS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PlayersPanelMeta.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.as_setPanelModeS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PlayersPanelMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.as_setPlayerHPS

- Kind: method
- Signature: (self, isAlly, index, percent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isAlly", 
      "index", 
      "percent"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PlayersPanelMeta.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.switchToOtherPlayer

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PlayersPanelMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.tryToSetPanelModeByMouse

- Kind: method
- Signature: (self, panelMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "panelMode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PlayersPanelMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Options", 
    "_getOptions", 
    "getDefaultValue"
  ], 
  "bases": [
    "account_helpers.settings_core.options.StorageAccountSetting"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting._getOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 3406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting.getDefaultValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 3410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.convertSettingToFeatures

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/players_panel.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.classic.players_panel.normalizeHealthPercent

- Kind: function
- Signature: (health, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "health", 
      "maxHealth"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/formatters.py", 
    "first_line": 38, 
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

- gui.Scaleform.daapi.view.battle.classic.players_panel.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.setState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IAbstractPeriodView — INHERITS → gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.isEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showBaseMarkers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showCalloutMessages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showInPlayerList (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showLocationMarkers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings.showStickyMarkers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleCommunicationsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener.updateDeadVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener.updateTeamHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener.updateVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleFieldListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.classic.players_panel.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PLAYERS_PANEL_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayerPanelStateSetting — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayerPanelStateSetting.read (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayerPanelStateSetting — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayerPanelStateSetting.write (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayerPanelStateSetting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.as_setChatCommandsVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.as_setOverrideExInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.as_setPanelHPBarVisibilityStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.as_setPanelModeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.as_setPlayerHPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.switchToOtherPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta.tryToSetPanelModeByMouse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanelMeta — INHERITS → gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._PlayersPanel__onBattleCommunicationSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._PlayersPanel__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._PlayersPanel__setMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._handleNextMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._handleShowExtendedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel.setInitialMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel.setLargeMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel.switchToOtherPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel.tryToSetPanelModeByMouse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel.updateVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel — INHERITS → gui.Scaleform.daapi.view.meta.PlayersPanelMeta.PlayersPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel — INHERITS → gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.PlayersPanel — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting._getOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.players_panel.VehicleHPInPlayersPanelSetting — INHERITS → account_helpers.settings_core.options.StorageAccountSetting (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.players_panel — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.players_panel — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.players_panel — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:34Z | runtime_introspection | Read-only REPL inventory: 115 symbols and 116 relationships.
