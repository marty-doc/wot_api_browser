# gui.battle_control.controllers.arena_load_ctrl runtime API

- Module: gui.battle_control.controllers.arena_load_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:02Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.arena_load_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ArenaLoadController", 
    "ArenaLoadPlayer", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "IArenaLoadCtrlListener", 
    "IArenaVehiclesController", 
    "IGameSessionController", 
    "IGameplayLogic", 
    "PlayerEventID", 
    "ViewComponentsController", 
    "absolute_import", 
    "avatar_getter", 
    "createArenaLoadController", 
    "dependency", 
    "uniprof"
  ]
}

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_clear", 
    "arenaLoadCompleted", 
    "gameSession", 
    "gameplay", 
    "getControllerID", 
    "invalidateArenaInfo", 
    "setViewComponents", 
    "spaceLoadCompleted", 
    "spaceLoadStarted", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_load_ctrl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_load_ctrl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_load_ctrl.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_load_ctrl.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_load_ctrl.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.spaceLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_load_ctrl.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.spaceLoadStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_load_ctrl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_load_ctrl.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_load_ctrl.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController"
  ]
}

### gui.battle_control.controllers.arena_load_ctrl.ArenaLoadPlayer.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ArenaLoadPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_load_ctrl.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "arenaLoadCompleted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_load_ctrl.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController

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

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController", 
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

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController", 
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

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController", 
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

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController", 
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

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController", 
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

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController", 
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

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController", 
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

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController", 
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

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController", 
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

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController", 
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

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController", 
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

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController", 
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

### gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController", 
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

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

### gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameSessionController"
}

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.addOneshotObserver

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameplayStateIDs", 
      "observerLifetimeObj", 
      "enterFn", 
      "exitFn"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.addStateEnterBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.addStateExitBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.addStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.goToLoginByDisconnectRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.goToLoginByError

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.goToLoginByEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.goToLoginByKick

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.goToLoginByRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.postStateEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.quitFromGame

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.removeStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.PlayerEventID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ACCOUNT_BECOME_NON_PLAYER", 
    "ACCOUNT_BECOME_PLAYER", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ARENA_LOADING", 
    "AVATAR_BECOME_NON_PLAYER", 
    "AVATAR_BECOME_PLAYER", 
    "AVATAR_SHOW_GUI", 
    "BATTLE_START", 
    "NON_PLAYER_BECOME_PLAYER", 
    "PREBATTLE_HIGHLIGHTS_START", 
    "PREBATTLE_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.arena_load_ctrl.ViewComponentsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_viewComponents", 
    "clearViewComponents", 
    "setViewComponents"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

### gui.battle_control.controllers.arena_load_ctrl.ViewComponentsController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.ViewComponentsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.arena_load_ctrl.ViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.arena_load_ctrl.createArenaLoadController

- Kind: function
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_load_ctrl.py", 
    "first_line": 110, 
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

- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController._clear (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.arenaLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.invalidateArenaInfo (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.spaceLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.spaceLoadStarted (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController — INHERITS → gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadPlayer — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.ArenaLoadPlayer.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ArenaLoadPlayer — INHERITS → gui.battle_control.controllers.arena_load_ctrl.ArenaLoadController (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener.arenaLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isAdult (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.battle_control.controllers.arena_load_ctrl.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.battle_control.controllers.arena_load_ctrl.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.start (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.stop (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic.tick (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.IGameplayLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl.PlayerEventID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl.ViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.arena_load_ctrl.ViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.arena_load_ctrl.ViewComponentsController — INHERITS → gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.arena_load_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.arena_load_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.arena_load_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.arena_load_ctrl — IMPORTS → helpers.uniprof (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:02Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 74 relationships.
