# gui.battle_control.controllers.anonymizer_fakes_ctrl runtime API

- Module: gui.battle_control.controllers.anonymizer_fakes_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:59Z
- Symbols: 116
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.anonymizer_fakes_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "AnonymizerFakesController", 
    "BATTLE_CTRL_ID", 
    "BattleCooldownManager", 
    "BattleUserActions", 
    "BattleUserEntity", 
    "BigWorld", 
    "CLIENT_ACTION_ID", 
    "ChatCoolDownError", 
    "CurrentBattleUserEntity", 
    "IAnonymizerFakesController", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "RelationsCacheRecord", 
    "USER_ACTION_ID", 
    "USER_TAG", 
    "UserEntityScope", 
    "UsersStorage", 
    "_ACTION_BY_TAG", 
    "_CREATION_UPDATED_TAGS", 
    "_IGNORED_DEPS_TAGS", 
    "_IGNORE_TMP_DEPS_TAGS", 
    "_RelationData", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "g_messengerEvents", 
    "getAvatarSessionID", 
    "logging", 
    "proto_getter", 
    "typing"
  ]
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_AnonymizerFakesController__addBattleFriend", 
    "_AnonymizerFakesController__addBattleIgnored", 
    "_AnonymizerFakesController__addBattleUser", 
    "_AnonymizerFakesController__arenaDP", 
    "_AnonymizerFakesController__avatarSessionID", 
    "_AnonymizerFakesController__buildBattleUser", 
    "_AnonymizerFakesController__clear", 
    "_AnonymizerFakesController__cooldown", 
    "_AnonymizerFakesController__fakeIDs", 
    "_AnonymizerFakesController__getAccDBID", 
    "_AnonymizerFakesController__isCooldown", 
    "_AnonymizerFakesController__mergeRelations", 
    "_AnonymizerFakesController__mergedDBIDs", 
    "_AnonymizerFakesController__modifyRelations", 
    "_AnonymizerFakesController__notifyModification", 
    "_AnonymizerFakesController__postProcs", 
    "_AnonymizerFakesController__relationsCache", 
    "_AnonymizerFakesController__removeBattleIgnored", 
    "addBattleFriend", 
    "addBattleIgnored", 
    "addTmpIgnored", 
    "addVehicleInfo", 
    "getControllerID", 
    "invalidateVehiclesInfo", 
    "mute", 
    "proto", 
    "removeBattleFriend", 
    "removeBattleIgnored", 
    "removeTmpIgnored", 
    "stopControl", 
    "unmute", 
    "updateVehiclesInfo", 
    "usersStorage"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IAnonymizerFakesController"
  ]
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__addBattleFriend

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__addBattleIgnored

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__addBattleUser

- Kind: method
- Signature: (self, vehicleData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__buildBattleUser

- Kind: method
- Signature: (self, vehicleData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__getAccDBID

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__isCooldown

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__mergeRelations

- Kind: method
- Signature: (self, vehicleData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__modifyRelations

- Kind: method
- Signature: (self, avatarSessionID, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "avatarSessionID", 
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__notifyModification

- Kind: method
- Signature: (self, vehicleData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__removeBattleIgnored

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.addBattleFriend

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.addBattleIgnored

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.addTmpIgnored

- Kind: method
- Signature: (self, avatarSessionID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "avatarSessionID", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.mute

- Kind: method
- Signature: (self, avatarSessionID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "avatarSessionID", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.removeBattleFriend

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.removeBattleIgnored

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.removeTmpIgnored

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.unmute

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/anonymizer/battle_cooldown_manager.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/anonymizer/battle_cooldown_manager.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ADD_FRIEND", 
    "ADD_IGNORED", 
    "REMOVE_FRIEND", 
    "REMOVE_IGNORED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getScope", 
    "_sessionProvider", 
    "getFullName", 
    "setSharedProps"
  ], 
  "bases": [
    "messenger.proto.entities.UserEntity"
  ]
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity._getScope

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity.setSharedProps

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.CLIENT_ACTION_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ADD_FRIEND", 
    "ADD_GROUP", 
    "ADD_IGNORED", 
    "APPROVE_FRIENDSHIP", 
    "CANCEL_FRIENDSHIP", 
    "CHANGE_GROUP", 
    "CREATE_USER_ROOM", 
    "FIND_USERS_BY_PREFIX", 
    "JOIN_CLAN_ROOM", 
    "JOIN_USER_ROOM", 
    "LEAVE_USER_ROOM", 
    "REMOVE_FRIEND", 
    "REMOVE_IGNORED", 
    "REMOVE_NOTE", 
    "RQ_FRIENDSHIP", 
    "RQ_HISTORY", 
    "SEARCH_USER_ROOM", 
    "SEND_MESSAGE", 
    "SET_MUTE", 
    "SET_NOTE", 
    "UNSET_MUTE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.ChatCoolDownError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientActionError"
  ]
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.ChatCoolDownError.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.ChatCoolDownError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getGuiType", 
    "getTags", 
    "isCurrentPlayer"
  ], 
  "bases": [
    "messenger.proto.entities.BattleUserEntity"
  ]
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity.getGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity.isCurrentPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/entities.py", 
    "first_line": 1107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addBattleFriend", 
    "addBattleIgnored", 
    "addTmpIgnored", 
    "getCtrlScope", 
    "mute", 
    "removeBattleFriend", 
    "removeBattleIgnored", 
    "removeTmpIgnored", 
    "unmute"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.addBattleFriend

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.addBattleIgnored

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.addTmpIgnored

- Kind: method
- Signature: (self, avatarSessionID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "avatarSessionID", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.mute

- Kind: method
- Signature: (self, avatarSessionID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "avatarSessionID", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.removeBattleFriend

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.removeBattleIgnored

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.removeTmpIgnored

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.unmute

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.MessengerStorageDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.MessengerStorageDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/descriptor.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_RelationsCacheRecord__addRelation", 
    "_RelationsCacheRecord__checkRelation", 
    "_RelationsCacheRecord__removeRelation", 
    "addFriend", 
    "addIgnored", 
    "addTmpIgnored", 
    "clear", 
    "getRecordID", 
    "isFriend", 
    "isIgnored", 
    "isTmpIgnored", 
    "pack", 
    "removeFriend", 
    "removeIgnored", 
    "removeTmpIgnored", 
    "unpack"
  ], 
  "bases": [
    "gui.battle_control.battle_cache.cache_records.AbstractCacheRecord"
  ]
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord._RelationsCacheRecord__addRelation

- Kind: method
- Signature: (self, vehicleID, relationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "relationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord._RelationsCacheRecord__checkRelation

- Kind: method
- Signature: (self, vehicleID, relationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "relationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord._RelationsCacheRecord__removeRelation

- Kind: method
- Signature: (self, vehicleID, relationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "relationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.addFriend

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.addIgnored

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.addTmpIgnored

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.getRecordID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.isFriend

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.isIgnored

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.isTmpIgnored

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.removeFriend

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.removeIgnored

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.removeTmpIgnored

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.unpack

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/cache_records.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_ACTION_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FRIEND_ADDED", 
    "FRIEND_REMOVED", 
    "GROUPS_CHANGED", 
    "IGNORED_ADDED", 
    "IGNORED_REMOVED", 
    "MUTE_SET", 
    "MUTE_UNSET", 
    "NOTE_CHANGED", 
    "SUBSCRIPTION_CHANGED", 
    "TMP_IGNORED_ADDED", 
    "TMP_IGNORED_REMOVED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG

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

### gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG", 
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

### gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG", 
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

### gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG", 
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

### gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG", 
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

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UserEntityScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "exclude", 
      "include"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exCurrent"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "includeEmpty"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "userID", 
      "protoType", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tags", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "members"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "category", 
      "name", 
      "isOpened"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl._RelationData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "databaseID", 
    "isValid", 
    "name", 
    "sessionID", 
    "vehicleID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl._RelationData.isValid

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl._RelationData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/anonymizer_fakes_ctrl.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.getAvatarSessionID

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
    "filename": "scripts/client/avatar_helpers/__init__.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### gui.battle_control.controllers.anonymizer_fakes_ctrl.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.anonymizer_fakes_ctrl.proto_getter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 200, 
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

- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__addBattleFriend (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__addBattleIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__addBattleUser (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__buildBattleUser (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__clear (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__getAccDBID (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__isCooldown (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__mergeRelations (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__modifyRelations (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__notifyModification (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController._AnonymizerFakesController__removeBattleIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.addBattleFriend (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.addBattleIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.addTmpIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.mute (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.removeBattleFriend (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.removeBattleIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.removeTmpIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.unmute (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController.updateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.AnonymizerFakesController — INHERITS → gui.battle_control.arena_info.interfaces.IAnonymizerFakesController (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleCooldownManager — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleCooldownManager — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleCooldownManager.lookupName (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleCooldownManager — INHERITS → gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserActions — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity._getScope (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity.getFullName (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity.setSharedProps (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.BattleUserEntity — INHERITS → messenger.proto.entities.UserEntity (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.CLIENT_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.ChatCoolDownError — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.ChatCoolDownError.getMessage (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.ChatCoolDownError — INHERITS → messenger.proto.shared_errors.ClientActionError (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity.getGuiType (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity.getTags (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity.isCurrentPlayer (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.CurrentBattleUserEntity — INHERITS → messenger.proto.entities.BattleUserEntity (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.addBattleFriend (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.addBattleIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.addTmpIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.mute (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.removeBattleFriend (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.removeBattleIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.removeTmpIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController.unmute (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.IAnonymizerFakesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.MessengerStorageDescriptor — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord._RelationsCacheRecord__addRelation (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord._RelationsCacheRecord__checkRelation (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord._RelationsCacheRecord__removeRelation (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.addFriend (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.addIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.addTmpIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.clear (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.getRecordID (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.isFriend (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.isIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.isTmpIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.pack (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.removeFriend (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.removeIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.removeTmpIgnored (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord.unpack (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.RelationsCacheRecord — INHERITS → gui.battle_control.battle_cache.cache_records.AbstractCacheRecord (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG.filterSharedTags (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UserEntityScope — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage._getCachedData (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage._setCachedData (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.addUser (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.all (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.clear (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getCount (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getGroups (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getList (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getUser (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.isClanMember (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.reduce (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.removeTags (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.removeUser (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.setUser (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage.switch (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl._RelationData — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl._RelationData.isValid (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl._RelationData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.proto_getter — DECLARES_METHOD → gui.battle_control.controllers.anonymizer_fakes_ctrl.proto_getter.get (Runtime class dictionary)
- gui.battle_control.controllers.anonymizer_fakes_ctrl.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.battle_control.controllers.anonymizer_fakes_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.anonymizer_fakes_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.anonymizer_fakes_ctrl — IMPORTS → constants (Runtime module namespace reference)
- gui.battle_control.controllers.anonymizer_fakes_ctrl — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.controllers.anonymizer_fakes_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:59Z | runtime_introspection | Read-only REPL inventory: 116 symbols and 118 relationships.
