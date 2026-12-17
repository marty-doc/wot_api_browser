# MusicControllerWWISE runtime API

- Module: MusicControllerWWISE
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:15Z
- Symbols: 82
- Resources: 0

## Runtime symbols

### MusicControllerWWISE

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "AMBIENT_EVENT_COMBAT", 
    "AMBIENT_EVENT_LOBBY", 
    "AMBIENT_EVENT_LOBBY_FORT", 
    "AMBIENT_EVENT_LOBBY_FORT_FINANCIAL_DEPT", 
    "AMBIENT_EVENT_LOBBY_FORT_INTENDANT_SERVICE", 
    "AMBIENT_EVENT_LOBBY_FORT_MILITARY_ACADEMY", 
    "AMBIENT_EVENT_LOBBY_FORT_MILITARY_SHOP", 
    "AMBIENT_EVENT_LOBBY_FORT_OFFICE", 
    "AMBIENT_EVENT_LOBBY_FORT_TANKODROME", 
    "AMBIENT_EVENT_LOBBY_FORT_TRAINING_DEPT", 
    "AMBIENT_EVENT_LOBBY_FORT_TRANSPORT_DEPT", 
    "AMBIENT_EVENT_LOBBY_FORT_TROPHY_BRIGADE", 
    "AMBIENT_EVENT_NONE", 
    "AMBIENT_EVENT_SHOP", 
    "AMBIENT_EVENT_STATISTICS", 
    "ARENA_PERIOD", 
    "BigWorld", 
    "FORT_MAPPING", 
    "ISpecialSoundCtrl", 
    "MUSIC_EVENT_COMBAT", 
    "MUSIC_EVENT_COMBAT_DRAW", 
    "MUSIC_EVENT_COMBAT_LOADING", 
    "MUSIC_EVENT_COMBAT_LOSE", 
    "MUSIC_EVENT_COMBAT_VICTORY", 
    "MUSIC_EVENT_LOBBY", 
    "MUSIC_EVENT_NONE", 
    "MusicController", 
    "ResMgr", 
    "WWISE", 
    "_ARENA_EVENTS", 
    "_ARENA_PERIOD_STATE", 
    "_ARENA_PERIOD_STATE_NAME", 
    "_BATTLE_RESULT_MUSIC_EVENTS", 
    "_CLIENT_OVERRIDDEN", 
    "_CMD_SERVER_CHANGE_HANGAR_AMBIENT", 
    "_CMD_SERVER_CHANGE_HANGAR_MUSIC", 
    "_ON_BECOME_PLAYER_STATES", 
    "_ON_VEHICLE_KILLED_EVENT", 
    "_SERVER_OVERRIDDEN", 
    "_xml", 
    "absolute_import", 
    "create", 
    "dependency", 
    "destroy", 
    "g_musicController", 
    "g_playerEvents", 
    "init", 
    "isPlayerAvatar", 
    "onBecomePlayer", 
    "onEnterArena", 
    "onLeaveArena", 
    "play", 
    "unloadCustomSounds", 
    "viewitems", 
    "viewvalues"
  ]
}

### MusicControllerWWISE.AMBIENT_EVENT_COMBAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.AMBIENT_EVENT_LOBBY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.AMBIENT_EVENT_LOBBY_FORT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.AMBIENT_EVENT_LOBBY_FORT_FINANCIAL_DEPT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.AMBIENT_EVENT_LOBBY_FORT_INTENDANT_SERVICE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.AMBIENT_EVENT_LOBBY_FORT_MILITARY_ACADEMY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.AMBIENT_EVENT_LOBBY_FORT_MILITARY_SHOP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.AMBIENT_EVENT_LOBBY_FORT_OFFICE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.AMBIENT_EVENT_LOBBY_FORT_TANKODROME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.AMBIENT_EVENT_LOBBY_FORT_TRAINING_DEPT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.AMBIENT_EVENT_LOBBY_FORT_TRANSPORT_DEPT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.AMBIENT_EVENT_LOBBY_FORT_TROPHY_BRIGADE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.AMBIENT_EVENT_NONE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.AMBIENT_EVENT_SHOP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.AMBIENT_EVENT_STATISTICS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.ARENA_PERIOD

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

### MusicControllerWWISE.ISpecialSoundCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "arenaMusicSetup", 
    "checkTagForSpecialVoice", 
    "getVoiceoverByTankmanTagOrVehicle", 
    "getVoiceoverSpecialModesByTag", 
    "setPlayerVehicle", 
    "specialVoice"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### MusicControllerWWISE.ISpecialSoundCtrl.arenaMusicSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MusicControllerWWISE.ISpecialSoundCtrl"
}

### MusicControllerWWISE.ISpecialSoundCtrl.checkTagForSpecialVoice

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.ISpecialSoundCtrl.setPlayerVehicle

- Kind: method
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclePublicInfo", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.ISpecialSoundCtrl.specialVoice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MusicControllerWWISE.ISpecialSoundCtrl"
}

### MusicControllerWWISE.MUSIC_EVENT_COMBAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.MUSIC_EVENT_COMBAT_DRAW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.MUSIC_EVENT_COMBAT_LOADING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.MUSIC_EVENT_COMBAT_LOSE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.MUSIC_EVENT_COMBAT_VICTORY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.MUSIC_EVENT_LOBBY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.MUSIC_EVENT_NONE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.MusicController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "MusicEvent", 
    "_MusicController__eraseOverridden", 
    "_MusicController__getArenaSoundEvent", 
    "_MusicController__getEvent", 
    "_MusicController__lastBattleResultEvents", 
    "_MusicController__loadConfig", 
    "_MusicController__loadCustomSounds", 
    "_MusicController__onArenaStateChanged", 
    "_MusicController__onArenaVehicleKilled", 
    "_MusicController__onEventNotificationsChanged", 
    "_MusicController__overrideEvents", 
    "_MusicController__specialSounds", 
    "_MusicController__updateOverridden", 
    "_getSoundEventById", 
    "changeHangarSound", 
    "destroy", 
    "init", 
    "isCompleted", 
    "isPlaying", 
    "muteMusic", 
    "onBecomePlayer", 
    "onEnterArena", 
    "onLeaveArena", 
    "play", 
    "reloadSounds", 
    "setAccountPremiumState", 
    "setEventParam", 
    "skipArenaChanges", 
    "stop", 
    "stopAmbient", 
    "stopEvent", 
    "stopMusic", 
    "unloadCustomSounds", 
    "unloadServerSounds"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### MusicControllerWWISE.MusicController._MusicController__eraseOverridden

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController._MusicController__getArenaSoundEvent

- Kind: method
- Signature: (self, eventId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController._MusicController__getEvent

- Kind: method
- Signature: (self, eventId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController._MusicController__loadConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController._MusicController__loadCustomSounds

- Kind: method
- Signature: (self, xmlName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xmlName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController._MusicController__onArenaStateChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController._MusicController__onArenaVehicleKilled

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController._MusicController__onEventNotificationsChanged

- Kind: method
- Signature: (self, notificationsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificationsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController._MusicController__overrideEvents

- Kind: method
- Signature: (self, eventNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventNames"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController._MusicController__updateOverridden

- Kind: method
- Signature: (self, eventID, typeId, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "typeId", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController._getSoundEventById

- Kind: method
- Signature: (self, soundEventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundEventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController.changeHangarSound

- Kind: method
- Signature: (self, notificationsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificationsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController.isCompleted

- Kind: method
- Signature: (self, soundEventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundEventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController.isPlaying

- Kind: method
- Signature: (self, soundEventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundEventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController.muteMusic

- Kind: method
- Signature: (self, isMute)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isMute"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController.onEnterArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController.onLeaveArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventId", 
      "params", 
      "checkIsPlaying"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController.reloadSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController.setAccountPremiumState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "restart"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController.setEventParam

- Kind: method
- Signature: (self, paramName, paramValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paramName", 
      "paramValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController.skipArenaChanges

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "MusicControllerWWISE.MusicController"
}

### MusicControllerWWISE.MusicController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController.stopAmbient

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController.stopEvent

- Kind: method
- Signature: (self, eventId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController.stopMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController.unloadCustomSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.MusicController.unloadServerSounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MusicControllerWWISE.MusicController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnect"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE._ARENA_PERIOD_STATE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### MusicControllerWWISE._CLIENT_OVERRIDDEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE._CMD_SERVER_CHANGE_HANGAR_AMBIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### MusicControllerWWISE._CMD_SERVER_CHANGE_HANGAR_MUSIC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### MusicControllerWWISE._ON_VEHICLE_KILLED_EVENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### MusicControllerWWISE._SERVER_OVERRIDDEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### MusicControllerWWISE.create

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
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.destroy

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
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.g_musicController

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "_MusicController__isOnArena", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_MusicController__ambient", 
      "type": "MusicControllerWWISE.MusicEvent"
    }, 
    {
      "name": "_MusicController__sndEventMusic", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_skipArenaChanges", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_MusicController__isPremiumAccount", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_MusicController__music", 
      "type": "MusicControllerWWISE.MusicEvent"
    }, 
    {
      "name": "_MusicController__soundEvents", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_MusicController__vehicleKilled", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_MusicController__overriddenEvents", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "MusicControllerWWISE.MusicController"
}

### MusicControllerWWISE.g_playerEvents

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

### MusicControllerWWISE.init

- Kind: function
- Signature: (arenaName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.isPlayerAvatar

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.onBecomePlayer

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
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.onEnterArena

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
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.onLeaveArena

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
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.play

- Kind: function
- Signature: (eventId=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.unloadCustomSounds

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
    "filename": "scripts/client/MusicControllerWWISE.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MusicControllerWWISE.viewitems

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

### MusicControllerWWISE.viewvalues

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
    "first_line": 296, 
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

- MusicControllerWWISE.ISpecialSoundCtrl — DECLARES_METHOD → MusicControllerWWISE.ISpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- MusicControllerWWISE.ISpecialSoundCtrl — DECLARES_METHOD → MusicControllerWWISE.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- MusicControllerWWISE.ISpecialSoundCtrl — DECLARES_METHOD → MusicControllerWWISE.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- MusicControllerWWISE.ISpecialSoundCtrl — DECLARES_METHOD → MusicControllerWWISE.ISpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- MusicControllerWWISE.ISpecialSoundCtrl — DECLARES_PROPERTY → MusicControllerWWISE.ISpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- MusicControllerWWISE.ISpecialSoundCtrl — DECLARES_PROPERTY → MusicControllerWWISE.ISpecialSoundCtrl.specialVoice (Runtime property descriptor)
- MusicControllerWWISE.ISpecialSoundCtrl — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController._MusicController__eraseOverridden (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController._MusicController__getArenaSoundEvent (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController._MusicController__getEvent (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController._MusicController__loadConfig (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController._MusicController__loadCustomSounds (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController._MusicController__onArenaStateChanged (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController._MusicController__onArenaVehicleKilled (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController._MusicController__onEventNotificationsChanged (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController._MusicController__overrideEvents (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController._MusicController__updateOverridden (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController._getSoundEventById (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController.changeHangarSound (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController.destroy (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController.init (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController.isCompleted (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController.isPlaying (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController.muteMusic (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController.onBecomePlayer (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController.onEnterArena (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController.onLeaveArena (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController.play (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController.reloadSounds (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController.setAccountPremiumState (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController.setEventParam (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController.stop (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController.stopAmbient (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController.stopEvent (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController.stopMusic (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController.unloadCustomSounds (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_METHOD → MusicControllerWWISE.MusicController.unloadServerSounds (Runtime class dictionary)
- MusicControllerWWISE.MusicController — DECLARES_PROPERTY → MusicControllerWWISE.MusicController.skipArenaChanges (Runtime property descriptor)
- MusicControllerWWISE.MusicController — INHERITS → __builtin__.object (Runtime class __bases__)
- MusicControllerWWISE — EXPOSES_RUNTIME_INSTANCE → MusicControllerWWISE.MusicController (Instance found in module global namespace)
- MusicControllerWWISE — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- MusicControllerWWISE — IMPORTS → BigWorld (Runtime module namespace reference)
- MusicControllerWWISE — IMPORTS → ResMgr (Runtime module namespace reference)
- MusicControllerWWISE — IMPORTS → WWISE (Runtime module namespace reference)
- MusicControllerWWISE — IMPORTS → helpers.dependency (Runtime module namespace reference)
- MusicControllerWWISE — IMPORTS → items._xml (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:15Z | runtime_introspection | Read-only REPL inventory: 82 symbols and 46 relationships.
