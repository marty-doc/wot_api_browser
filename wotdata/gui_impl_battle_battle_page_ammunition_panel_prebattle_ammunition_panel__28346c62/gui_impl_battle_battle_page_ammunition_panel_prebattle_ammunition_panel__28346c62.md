# gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject runtime API

- Module: gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:02Z
- Symbols: 119
- Resources: 0

## Runtime symbols

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_VIEW_ALIASES", 
    "COUNTDOWN_STATE", 
    "IAbstractPeriodView", 
    "IAmmoListener", 
    "IBattleSessionProvider", 
    "IPrebattleSetupsListener", 
    "MethodsRules", 
    "PrebattleAmmunitionPanelInject", 
    "PrebattleAmmunitionPanelView", 
    "PrebattleAmmunitionPanelViewMeta", 
    "State", 
    "absolute_import", 
    "dependency", 
    "hasAliveInject"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.BATTLE_VIEW_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 129, 
  "attribute_names": [
    "ACCURACY_DECORATIVE_CROSSHAIR", 
    "AUTORELOADER_SURGE_WIDGET", 
    "AUXILIARY_ROCKET_LAUNCHER_WIDGET", 
    "BATTLE_DAMAGE_LOG_PANEL", 
    "BATTLE_END_WARNING_PANEL", 
    "BATTLE_HINT", 
    "BATTLE_LEVEL_PANEL", 
    "BATTLE_LOADING", 
    "BATTLE_MESSENGER", 
    "BATTLE_NOTIFIER", 
    "BATTLE_ROYALE_WINNER_CONGRATS", 
    "BATTLE_STATISTIC_DATA_CONTROLLER", 
    "BATTLE_TEAM_PANEL", 
    "BATTLE_TIMER", 
    "BATTLE_VEHICLE_CONFIGURATOR", 
    "BATTLE_VEH_MODULES_CONFIGURATOR_CMP", 
    "BR_PLAYER_STATS_IN_BATTLE", 
    "BR_RESPAWN_MESSAGE_PANEL", 
    "BR_SELECT_RESPAWN", 
    "BR_SHAMROCK_COLLECT", 
    "BR_SHAMROCK_CONTROLLER", 
    "BR_SHAMROCK_SIDEBAR", 
    "BR_TIMERS_PANEL", 
    "BUSTLE_FEED_WIDGET", 
    "CALLOUT_PANEL", 
    "CHARGEABLE_BURST_WIDGET", 
    "CHARGE_SHOT_WIDGET", 
    "COMP7_BANS_PROGRESS_WIDGET", 
    "COMP7_BANS_WIDGET", 
    "COMP7_SIXTH_SENSE_INDICATOR", 
    "COMP7_TANK_CAROUSEL", 
    "COMP7_TANK_CAROUSEL_FILTER_POPOVER", 
    "CONCENTRATION_DECORATIVE_CROSSHAIR", 
    "CONCENTRATION_WIDGET", 
    "CONSUMABLES_PANEL", 
    "CORRODING_SHOT_INDICATOR", 
    "CROSSHAIR_PANEL", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_INFO_PANEL", 
    "DAMAGE_PANEL", 
    "DEATH_CAM_HUD", 
    "DEBUG_PANEL", 
    "DECORATIVE_CROSSHAIR_PANEL", 
    "DUAL_GUN_PANEL", 
    "EVENT_BUFFS_PANEL", 
    "EVENT_DESTROY_TIMERS_PANEL", 
    "EVENT_OBJECTIVES", 
    "EVENT_POINT_COUNTER", 
    "EVENT_POSTMORTEM_PANEL", 
    "EVENT_STATS", 
    "EVENT_TIMER", 
    "FLAG_NOTIFICATION", 
    "FRAG_CORRELATION_BAR", 
    "FRAG_PANEL", 
    "FULLSCREEN_MAP", 
    "FULL_STATS", 
    "FURY_DECORATIVE_CROSSHAIR", 
    "GAME_MESSAGES_PANEL", 
    "GRINCH_HUD", 
    "HELP_DETAILED", 
    "HINT_PANEL", 
    "HIT_DIRECTION", 
    "KILL_CAM_SOUND_PLAYER", 
    "LOW_CHARGE_SHOT_WIDGET", 
    "MAPS_TRAINING_GOALS", 
    "MAP_INFO_TIP", 
    "MARKERS_2D", 
    "MINIMAP", 
    "NEWBIE_HINT", 
    "OVERHEAT_DECORATIVE_CROSSHAIR", 
    "PENETRATION_PANEL", 
    "PERSONAL_RESERVES_TAB", 
    "PIERCING_DEBUG_PANEL", 
    "PILLBOX_SIEGE_DECORATIVE_CROSSHAIR", 
    "PILLBOX_SIEGE_WIDGET", 
    "PLAYERS_PANEL", 
    "PLAYERS_PANEL_EVENT", 
    "PLAYER_MESSAGES", 
    "POINT_OF_INTEREST_NOTIFICATIONS_PANEL", 
    "POSTMORTEM_INFO_PAGE", 
    "POSTMORTEM_PANEL", 
    "POWER_WIDGET", 
    "PREBATTLE_AMMUNITION_PANEL", 
    "PREBATTLE_TIMER", 
    "PREDICTION_INDICATOR", 
    "PROPELLANT_GUN_WIDGET", 
    "PVE_PLAYER_LIVES", 
    "PVE_PRIMARY_OBJECTIVE", 
    "PVE_PROGRESS_COUNTER", 
    "PVE_SECONDARY_OBJECTIVES", 
    "QUEST_PROGRESS_TOP_VIEW", 
    "RADAR_BUTTON", 
    "RADIAL_MENU", 
    "RECHARGEABLE_NITRO_WIDGET", 
    "REPAIR_POINT_TIMER", 
    "REPORT_BUG", 
    "RIBBONS_PANEL", 
    "ROCKET_ACCELERATOR_INDICATOR", 
    "ROLE_DESCRIPTION", 
    "SHELL_CALIBRATION_WIDGET", 
    "SHELL_PARAMS_SWITCHER_WIDGET", 
    "SIEGE_MODE_INDICATOR", 
    "SIGHT_POINTER_SPOTTED_INDICATOR", 
    "SIGHT_POINTER_UNDER_SCANNING_INDICATOR", 
    "SIGHT_POINTER_WIDGET", 
    "SITUATION_INDICATORS", 
    "SIXTH_SENSE", 
    "SPECTATOR_VIEW", 
    "SPEC_BOOST_MODE_WIDGET", 
    "STAGED_JET_BOOSTERS_WIDGET", 
    "STANCE_DANCE_WIDGET_FIGHT", 
    "STANCE_DANCE_WIDGET_TURBO", 
    "STATIONARY_RELOAD_WIDGET", 
    "STATUS_NOTIFICATIONS_PANEL", 
    "SUPPORT_WEAPON", 
    "TAB_CONTENT", 
    "TARGET_DESIGNATOR_UNSPOTTED_MARKER", 
    "TARGET_DESIGNATOR_WIDGET", 
    "TEAM_BASES_PANEL", 
    "TEMPERATURE_GUN_HEAT_ZONES_WIDGET", 
    "TEMPERATURE_GUN_OVERHEAT_DECORATIVE_CROSSHAIR", 
    "TEMPERATURE_GUN_OVERHEAT_WIDGET", 
    "TIMERS_PANEL", 
    "UPGRADE_PANEL", 
    "VEHICLE_ERROR_MESSAGES", 
    "VEHICLE_MECHANICS_PANELS", 
    "VEHICLE_MESSAGES", 
    "WHEELED_DASH_WIDGET", 
    "WIDGETS_PANEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.COUNTDOWN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "START", 
    "STOP", 
    "UNDEFINED", 
    "VISIBLE", 
    "WAIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView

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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView.hideCountdown

- Kind: method
- Signature: (self, state, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView.hideTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView.setAdditionalInfo

- Kind: method
- Signature: (self, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView.setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView.updateBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAmmoListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "handleAmmoKey", 
    "isActive", 
    "setCurrentShellCD", 
    "setNextShellCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAmmoListener.handleAmmoKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAmmoListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAmmoListener.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAmmoListener"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAmmoListener.setCurrentShellCD

- Kind: method
- Signature: (self, shellCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAmmoListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAmmoListener.setNextShellCD

- Kind: method
- Signature: (self, shellCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAmmoListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/ammo_ctrl.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider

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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "hideSetupsView", 
    "onArenaLoaded", 
    "showSetupsView", 
    "stopSetupsSelection", 
    "updateVehicleParams", 
    "updateVehicleSetups"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener.hideSetupsView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener.onArenaLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener.showSetupsView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "isArenaLoaded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener.stopSetupsSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener.updateVehicleParams

- Kind: method
- Signature: (self, vehicle, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "factors"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener.updateVehicleSetups

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_setups_ctrl.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leave"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules.delay

- Kind: method
- Signature: (self, delayerName, notification, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "delayerName", 
      "notification"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules.isDelayerProcessed

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delayerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules.isSkipable

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules.processDelayer

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delayerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules.skip

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules.skipListenerNotification

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "wrapper"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_PrebattleAmmunitionPanelInject__currShellCD", 
    "_PrebattleAmmunitionPanelInject__isViewActive", 
    "_PrebattleAmmunitionPanelInject__isViewLoaded", 
    "_PrebattleAmmunitionPanelInject__nextShellCD", 
    "_PrebattleAmmunitionPanelInject__onSwitchLayout", 
    "_PrebattleAmmunitionPanelInject__onViewLoaded", 
    "_PrebattleAmmunitionPanelInject__sessionProvider", 
    "_PrebattleAmmunitionPanelInject__timeLeft", 
    "_addInjectContentListeners", 
    "_dispose", 
    "_getShowShadows", 
    "_hideSetupsView", 
    "_makeInjectView", 
    "_onPopulate", 
    "_removeInjectContentListeners", 
    "_state", 
    "_switchLayout", 
    "_updateCurrentState", 
    "hideCountdown", 
    "hideSetupsView", 
    "isActive", 
    "onArenaLoaded", 
    "onViewIsHidden", 
    "setCountdown", 
    "setCurrentShellCD", 
    "setNextShellCD", 
    "showSetupsView", 
    "stopSetupsSelection", 
    "updateVehicleSetups"
  ], 
  "bases": [
    "gui.shared.utils.MethodsRules.MethodsRules", 
    "gui.Scaleform.daapi.view.meta.PrebattleAmmunitionPanelViewMeta.PrebattleAmmunitionPanelViewMeta", 
    "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener", 
    "gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._PrebattleAmmunitionPanelInject__onSwitchLayout

- Kind: method
- Signature: (self, groupID, layoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupID", 
      "layoutIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_inject.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._PrebattleAmmunitionPanelInject__onViewLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_inject.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._addInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_inject.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_inject.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._getShowShadows

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_inject.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._hideSetupsView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "useAnim"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_inject.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._makeInjectView

- Kind: method
- Signature: (self, vehicle, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_inject.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_inject.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._removeInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_inject.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._switchLayout

- Kind: method
- Signature: (self, groupID, layoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupID", 
      "layoutIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_inject.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._updateCurrentState

- Kind: method
- Signature: (self, isArenaLoaded)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isArenaLoaded"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_inject.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.hideCountdown

- Kind: method
- Signature: (self, state, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_inject.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.hideSetupsView

- Kind: method
- Signature: (injectAdapor, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "injectAdapor"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.onArenaLoaded

- Kind: method
- Signature: (injectAdapor, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "injectAdapor"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.onViewIsHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_inject.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_inject.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.setCurrentShellCD

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.setNextShellCD

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.showSetupsView

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.stopSetupsSelection

- Kind: method
- Signature: (injectAdapor, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "injectAdapor"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.updateVehicleSetups

- Kind: method
- Signature: (injectAdapor, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "injectAdapor"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_PrebattleAmmunitionPanelView__addListeners", 
    "_PrebattleAmmunitionPanelView__ammunitionPanel", 
    "_PrebattleAmmunitionPanelView__changeSetup", 
    "_PrebattleAmmunitionPanelView__eventManager", 
    "_PrebattleAmmunitionPanelView__onChangeSetupByButton", 
    "_PrebattleAmmunitionPanelView__onChangeSetupByKey", 
    "_PrebattleAmmunitionPanelView__onSettingsApplied", 
    "_PrebattleAmmunitionPanelView__removeListeners", 
    "_PrebattleAmmunitionPanelView__settingsCore", 
    "_PrebattleAmmunitionPanelView__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoaded", 
    "_onLoading", 
    "createContextMenu", 
    "createToolTipContent", 
    "onSwitchLayout", 
    "onViewLoaded", 
    "setCurrentShellCD", 
    "setNextShellCD", 
    "setTimer", 
    "updateState", 
    "updateViewActive", 
    "updateViewVehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__changeSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hudGroupID", 
      "newLayoutIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__onChangeSetupByButton

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__onChangeSetupByKey

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__onSettingsApplied

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView._onLoading

- Kind: method
- Signature: (self, currShellCD, nextShellCD, state, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currShellCD", 
      "nextShellCD", 
      "state"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView.setCurrentShellCD

- Kind: method
- Signature: (self, shellCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView.setNextShellCD

- Kind: method
- Signature: (self, shellCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView.setTimer

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView.updateState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView.updateViewActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView.updateViewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "fullUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_hideS", 
    "as_setIsInLoadingS", 
    "as_showS", 
    "as_showShadowsS", 
    "onViewIsHidden"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta.as_hideS

- Kind: method
- Signature: (self, useAnim)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "useAnim"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PrebattleAmmunitionPanelViewMeta.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta.as_setIsInLoadingS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PrebattleAmmunitionPanelViewMeta.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta.as_showS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PrebattleAmmunitionPanelViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta.as_showShadowsS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PrebattleAmmunitionPanelViewMeta.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta.onViewIsHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PrebattleAmmunitionPanelViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BATTLELOADING", 
    "PREBATTLE", 
    "PREBATTLENOTCONFIRMED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.hasAliveInject

- Kind: function
- Signature: (deadUnexpected=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "deadUnexpected"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 18, 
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

- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.BATTLE_VIEW_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.COUNTDOWN_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView.setState (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAbstractPeriodView — INHERITS → gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAmmoListener — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAmmoListener.handleAmmoKey (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAmmoListener — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAmmoListener.setCurrentShellCD (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAmmoListener — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAmmoListener.setNextShellCD (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAmmoListener — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAmmoListener.isActive (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IAmmoListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener.hideSetupsView (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener.onArenaLoaded (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener.showSetupsView (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener.stopSetupsSelection (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener.updateVehicleParams (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener.updateVehicleSetups (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.IPrebattleSetupsListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules.clear (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules.delay (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules.isDelayerProcessed (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules.isSkipable (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules.processDelayer (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules.skip (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules.skipListenerNotification (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.MethodsRules — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._PrebattleAmmunitionPanelInject__onSwitchLayout (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._PrebattleAmmunitionPanelInject__onViewLoaded (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._addInjectContentListeners (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._dispose (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._getShowShadows (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._hideSetupsView (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._makeInjectView (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._onPopulate (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._removeInjectContentListeners (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._switchLayout (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject._updateCurrentState (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.hideCountdown (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.hideSetupsView (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.onArenaLoaded (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.onViewIsHidden (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.setCountdown (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.setCurrentShellCD (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.setNextShellCD (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.showSetupsView (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.stopSetupsSelection (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.updateVehicleSetups (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject.isActive (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — INHERITS → gui.Scaleform.daapi.view.meta.PrebattleAmmunitionPanelViewMeta.PrebattleAmmunitionPanelViewMeta (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — INHERITS → gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — INHERITS → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelInject — INHERITS → gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta.as_hideS (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta.as_setIsInLoadingS (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta.as_showS (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta.as_showShadowsS (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta.onViewIsHidden (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelViewMeta — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__addListeners (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__changeSetup (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__onChangeSetupByButton (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__onChangeSetupByKey (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__onSettingsApplied (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__removeListeners (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView._finalize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView._initialize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView._onLoaded (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView._onLoading (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView.createContextMenu (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView.setCurrentShellCD (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView.setNextShellCD (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView.setTimer (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView.updateState (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView.updateViewActive (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView.updateViewVehicle (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView.viewModel (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.PrebattleAmmunitionPanelView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject.State — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_inject — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:02Z | runtime_introspection | Read-only REPL inventory: 119 symbols and 122 relationships.
