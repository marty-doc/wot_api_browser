# gui.battle_control.controllers.dyn_squad_functional runtime API

- Module: gui.battle_control.controllers.dyn_squad_functional
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:15Z
- Symbols: 137
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.dyn_squad_functional

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "ACTION_MESSAGE_TYPE", 
    "BATTLE_CTRL_ID", 
    "ClientActionMessage", 
    "CommandMapping", 
    "DYN_SQUAD_TYPE", 
    "DynSquadArenaController", 
    "DynSquadFunctional", 
    "DynSquadMessagesController", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "FULL_SQUAD_MEMBERS_COUNT", 
    "IAnonymizerController", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "IS_CHINA", 
    "Keys", 
    "LOG_DEBUG", 
    "R", 
    "SQUAD_MEMBERS_COUNT", 
    "SoundEffectsId", 
    "TYPE_CHECKING", 
    "USER_TAG", 
    "VOIP", 
    "_DYN_SQUAD_ASSISTANCE_BEEN_REQUESTED", 
    "_DYN_SQUAD_BEEN_EXCLUDED_PLATOON", 
    "_DYN_SQUAD_LEFT_PLATOON", 
    "_DYN_SQUAD_PLATOON_CREATED", 
    "_DYN_SQUAD_PLATOON_DISMISSED", 
    "_DYN_SQUAD_PLATOON_JOINED", 
    "_DYN_SQUAD_PLAYER_JOINED_PLATOON", 
    "_DynSquadActionMessage", 
    "_DynSquadSoundsController", 
    "_R_DYN_SQUAD", 
    "_getVIOPState", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "g_messengerEvents", 
    "getKey", 
    "getReadableKey", 
    "prbInvitesProperty", 
    "sf_battle", 
    "viewitems"
  ]
}

### gui.battle_control.controllers.dyn_squad_functional.ACTION_MESSAGE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMMENDATIONS", 
    "DYN_SQUAD", 
    "ERROR", 
    "FAIRPLAY_WARNING", 
    "PLAYER", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.dyn_squad_functional.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getMessage", 
    "getType", 
    "setMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatMessage"
  ]
}

### gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage.setMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DYN_SQUAD_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALLY", 
    "ENEMY", 
    "OWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_DynSquadArenaController__handleBattleLoading", 
    "_DynSquadArenaController__handleModifiedInvitesList", 
    "_DynSquadArenaController__onReceivedInviteModified", 
    "_DynSquadArenaController__onSentInviteListModified", 
    "_iAmJoinedSquad", 
    "_inviteReceived", 
    "_inviteSent", 
    "_someoneJoinedAlliedSquad", 
    "_someoneJoinedEnemySquad", 
    "_someoneJoinedMySquad", 
    "_squadCreatedByAllies", 
    "_squadCreatedByEnemies", 
    "_squadCreatedImOwner", 
    "_squadCreatedImRecruit", 
    "destroy", 
    "prbInvites", 
    "process"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._DynSquadArenaController__handleBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._DynSquadArenaController__handleModifiedInvitesList

- Kind: method
- Signature: (self, added, changed, deleted, inviteDataReceiver, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "added", 
      "changed", 
      "deleted", 
      "inviteDataReceiver", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._DynSquadArenaController__onReceivedInviteModified

- Kind: method
- Signature: (self, added, changed, deleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "added", 
      "changed", 
      "deleted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._DynSquadArenaController__onSentInviteListModified

- Kind: method
- Signature: (self, added, changed, deleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "added", 
      "changed", 
      "deleted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._iAmJoinedSquad

- Kind: method
- Signature: (self, squadNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._inviteReceived

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._inviteSent

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._someoneJoinedAlliedSquad

- Kind: method
- Signature: (self, squadNum, receiver)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "squadNum", 
      "receiver"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._someoneJoinedEnemySquad

- Kind: method
- Signature: (self, squadNum, receiver)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "squadNum", 
      "receiver"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._someoneJoinedMySquad

- Kind: method
- Signature: (self, squadNum, receiver)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "squadNum", 
      "receiver"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._squadCreatedByAllies

- Kind: method
- Signature: (self, squadNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._squadCreatedByEnemies

- Kind: method
- Signature: (self, squadNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._squadCreatedImOwner

- Kind: method
- Signature: (self, squadNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._squadCreatedImRecruit

- Kind: method
- Signature: (self, squadNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController.prbInvites

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController.process

- Kind: method
- Signature: (self, playerVehVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerVehVO", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_DynSquadFunctional__checkIfAccountCreatedOrJoinedDynSquad", 
    "_DynSquadFunctional__eManager", 
    "_DynSquadFunctional__msgsCtrl", 
    "_DynSquadFunctional__soundCtrl", 
    "_DynSquadFunctional__wasOwnSquadCreated", 
    "getControllerID", 
    "onDynSquadCreatedOrJoined", 
    "stopControl", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional._DynSquadFunctional__checkIfAccountCreatedOrJoinedDynSquad

- Kind: method
- Signature: (self, playerVehVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerVehVO", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_DynSquadMessagesController__getState", 
    "_DynSquadMessagesController__sendMessage", 
    "_iAmJoinedSquad", 
    "_inviteReceived", 
    "_inviteSent", 
    "_someoneJoinedAlliedSquad", 
    "_someoneJoinedMySquad", 
    "_squadCreatedByAllies", 
    "_squadCreatedByEnemies", 
    "_squadCreatedImOwner", 
    "_squadCreatedImRecruit"
  ], 
  "bases": [
    "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
  ]
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._DynSquadMessagesController__getState

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._DynSquadMessagesController__sendMessage

- Kind: method
- Signature: (self, resource, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._iAmJoinedSquad

- Kind: method
- Signature: (self, squadNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._inviteReceived

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController", 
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

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._inviteSent

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._someoneJoinedAlliedSquad

- Kind: method
- Signature: (self, squadNum, receiver)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "squadNum", 
      "receiver"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._someoneJoinedMySquad

- Kind: method
- Signature: (self, squadNum, receiver)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "squadNum", 
      "receiver"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._squadCreatedByAllies

- Kind: method
- Signature: (self, squadNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._squadCreatedByEnemies

- Kind: method
- Signature: (self, squadNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._squadCreatedImOwner

- Kind: method
- Signature: (self, squadNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._squadCreatedImRecruit

- Kind: method
- Signature: (self, squadNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.EVENT_BUS_SCOPE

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

### gui.battle_control.controllers.dyn_squad_functional.FULL_SQUAD_MEMBERS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "isAnonymized", 
    "isEnabled", 
    "isInBattle", 
    "isRestricted", 
    "onStateChanged", 
    "setAnonymized"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController.isAnonymized

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController"
}

### gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController"
}

### gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController"
}

### gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController.isRestricted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController"
}

### gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController.setAnonymized

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController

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

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController", 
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

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController", 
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

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController", 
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

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController", 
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

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController", 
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

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController", 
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

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController", 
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

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController", 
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

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController", 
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

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController", 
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

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController", 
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

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController", 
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

### gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider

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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider"
}

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider", 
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

### gui.battle_control.controllers.dyn_squad_functional.IS_CHINA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.battle_control.controllers.dyn_squad_functional.LOG_DEBUG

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

### gui.battle_control.controllers.dyn_squad_functional.SQUAD_MEMBERS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.dyn_squad_functional.SoundEffectsId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ACTIVATE_ADDITIONAL_BRIEFING", 
    "ACTIVATE_BATTLE_PAYMENTS", 
    "ACTIVATE_DEFENCE_PERIOD", 
    "ACTIVATE_EVACUATION", 
    "ACTIVATE_HEAVY_TRUCKS", 
    "ACTIVATE_MILITARY_MANEUVERS", 
    "ACTIVATE_REQUISITION", 
    "ACTIVATE_SPECIALMISSION", 
    "ACTIVATE_TACTICAL_TRAINING", 
    "BATTLE_ROOM_TIMER_ALERT", 
    "CS_ANIMATION_DIVISION_DOWN", 
    "CS_ANIMATION_DIVISION_UP", 
    "CS_ANIMATION_DIVISION_UP_ALT", 
    "CS_ANIMATION_LEAGUE_DOWN", 
    "CS_ANIMATION_LEAGUE_UP", 
    "DEACTIVATE_DEFENCE_PERIOD", 
    "DYN_SQUAD_STARTING_DYNAMIC_PLATOON", 
    "EARN_CREDITS", 
    "EARN_CREDITS_GOLD", 
    "EARN_CRYSTAL", 
    "EARN_DEFAULT_SOUND", 
    "EARN_EQUIP_COIN", 
    "EARN_EVENT_COIN", 
    "EARN_GOLD", 
    "END_BUILDING_PROCESS_POSTFIX", 
    "ENEMY_DIRECTION_HOVER", 
    "ENEMY_DIRECTION_SELECTED", 
    "FORT_CLAN_WAR_DECLARED", 
    "MY_DIRECTION_SELECTED", 
    "RUDY_DOG", 
    "SELECT_RADIAL_BUTTON", 
    "SPEND_CREDITS", 
    "SPEND_CREDITS_GOLD", 
    "SPEND_CRYSTAL", 
    "SPEND_DEFAULT_SOUND", 
    "SPEND_EVENT_COIN", 
    "SPEND_GOLD", 
    "TRANSPORT_APPROVE", 
    "TRANSPORT_ENTER", 
    "TRANSPORT_EXIT", 
    "TRANSPORT_FIRST_STEP", 
    "TRANSPORT_NEXT_STEP", 
    "_FORT_CLAN_WAR_RESULT_PREFIX", 
    "getEndBuildingProcess", 
    "getFortClanWarResult"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.controllers.dyn_squad_functional.SoundEffectsId.getEndBuildingProcess

- Kind: method
- Signature: (cls, buildingID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.SoundEffectsId", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "buildingID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/SoundEffectsId.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.SoundEffectsId.getFortClanWarResult

- Kind: method
- Signature: (cls, battleResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.SoundEffectsId", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResult"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/SoundEffectsId.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.battle_control.controllers.dyn_squad_functional.USER_TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.dyn_squad_functional.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional._DYN_SQUAD_ASSISTANCE_BEEN_REQUESTED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.dyn_squad_functional._DYN_SQUAD_BEEN_EXCLUDED_PLATOON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.dyn_squad_functional._DYN_SQUAD_LEFT_PLATOON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.dyn_squad_functional._DYN_SQUAD_PLATOON_CREATED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.dyn_squad_functional._DYN_SQUAD_PLATOON_DISMISSED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.dyn_squad_functional._DYN_SQUAD_PLATOON_JOINED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.dyn_squad_functional._DYN_SQUAD_PLAYER_JOINED_PLATOON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.dyn_squad_functional._DynSquadActionMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "squadNum", 
    "squadType"
  ], 
  "bases": [
    "messenger.proto.shared_messages.ClientActionMessage"
  ]
}

### gui.battle_control.controllers.dyn_squad_functional._DynSquadActionMessage.squadNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional._DynSquadActionMessage"
}

### gui.battle_control.controllers.dyn_squad_functional._DynSquadActionMessage.squadType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional._DynSquadActionMessage"
}

### gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_DynSquadSoundsController__playSound", 
    "_iAmJoinedSquad", 
    "_inviteReceived", 
    "_someoneJoinedMySquad", 
    "_squadCreatedImOwner", 
    "_squadCreatedImRecruit", 
    "app"
  ], 
  "bases": [
    "gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController"
  ]
}

### gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._DynSquadSoundsController__playSound

- Kind: method
- Signature: (self, sound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sound"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._iAmJoinedSquad

- Kind: method
- Signature: (self, squadNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._inviteReceived

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._someoneJoinedMySquad

- Kind: method
- Signature: (self, squadNum, receiver)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "squadNum", 
      "receiver"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._squadCreatedImOwner

- Kind: method
- Signature: (self, squadNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._squadCreatedImRecruit

- Kind: method
- Signature: (self, squadNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController"
}

### gui.battle_control.controllers.dyn_squad_functional._getVIOPState

- Kind: function
- Signature: (key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/dyn_squad_functional.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.getKey

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/key_mapping.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.getReadableKey

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/key_mapping.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.dyn_squad_functional.prbInvitesProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.battle_control.controllers.dyn_squad_functional.sf_battle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

### gui.battle_control.controllers.dyn_squad_functional.viewitems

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
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.dyn_squad_functional.ACTION_MESSAGE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage.getMessage (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage.getType (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage.setMessage (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.ClientActionMessage — INHERITS → messenger.proto.interfaces.IChatMessage (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.DYN_SQUAD_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._DynSquadArenaController__handleBattleLoading (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._DynSquadArenaController__handleModifiedInvitesList (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._DynSquadArenaController__onReceivedInviteModified (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._DynSquadArenaController__onSentInviteListModified (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._iAmJoinedSquad (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._inviteReceived (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._inviteSent (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._someoneJoinedAlliedSquad (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._someoneJoinedEnemySquad (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._someoneJoinedMySquad (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._squadCreatedByAllies (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._squadCreatedByEnemies (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._squadCreatedImOwner (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController._squadCreatedImRecruit (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController.destroy (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController.process (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController — DECLARES_PROPERTY → gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController.prbInvites (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional._DynSquadFunctional__checkIfAccountCreatedOrJoinedDynSquad (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional.updateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadFunctional — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._DynSquadMessagesController__getState (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._DynSquadMessagesController__sendMessage (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._iAmJoinedSquad (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._inviteReceived (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._inviteSent (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._someoneJoinedAlliedSquad (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._someoneJoinedMySquad (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._squadCreatedByAllies (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._squadCreatedByEnemies (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._squadCreatedImOwner (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController._squadCreatedImRecruit (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.DynSquadMessagesController — INHERITS → gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController.setAnonymized (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController — DECLARES_PROPERTY → gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController.isAnonymized (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController — DECLARES_PROPERTY → gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController.isEnabled (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController — DECLARES_PROPERTY → gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController.isInBattle (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController — DECLARES_PROPERTY → gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController.isRestricted (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.IAnonymizerController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.SoundEffectsId — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.SoundEffectsId.getEndBuildingProcess (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.SoundEffectsId — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.SoundEffectsId.getFortClanWarResult (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.SoundEffectsId — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.USER_TAG — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.USER_TAG — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.USER_TAG — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.USER_TAG.filterSharedTags (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.USER_TAG — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadActionMessage — DECLARES_PROPERTY → gui.battle_control.controllers.dyn_squad_functional._DynSquadActionMessage.squadNum (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadActionMessage — DECLARES_PROPERTY → gui.battle_control.controllers.dyn_squad_functional._DynSquadActionMessage.squadType (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadActionMessage — INHERITS → messenger.proto.shared_messages.ClientActionMessage (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._DynSquadSoundsController__playSound (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._iAmJoinedSquad (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._inviteReceived (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._someoneJoinedMySquad (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._squadCreatedImOwner (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController — DECLARES_METHOD → gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController._squadCreatedImRecruit (Runtime class dictionary)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController — DECLARES_PROPERTY → gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController.app (Runtime property descriptor)
- gui.battle_control.controllers.dyn_squad_functional._DynSquadSoundsController — INHERITS → gui.battle_control.controllers.dyn_squad_functional.DynSquadArenaController (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.prbInvitesProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional.sf_battle — INHERITS → gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.battle_control.controllers.dyn_squad_functional — IMPORTS → CommandMapping (Runtime module namespace reference)
- gui.battle_control.controllers.dyn_squad_functional — IMPORTS → Event (Runtime module namespace reference)
- gui.battle_control.controllers.dyn_squad_functional — IMPORTS → Keys (Runtime module namespace reference)
- gui.battle_control.controllers.dyn_squad_functional — IMPORTS → VOIP (Runtime module namespace reference)
- gui.battle_control.controllers.dyn_squad_functional — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.dyn_squad_functional — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.battle_control.controllers.dyn_squad_functional — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.battle_control.controllers.dyn_squad_functional — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:15Z | runtime_introspection | Read-only REPL inventory: 137 symbols and 129 relationships.
