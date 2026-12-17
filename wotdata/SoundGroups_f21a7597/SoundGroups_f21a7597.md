# SoundGroups runtime API

- Module: SoundGroups
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:36Z
- Symbols: 105
- Resources: 0

## Runtime symbols

### SoundGroups

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "BigWorld", 
    "CREW_GENDER_SWITCHES", 
    "CUSTOM_MP3_EVENTS", 
    "DEBUG_TRACE_EFFECTLIST", 
    "DEBUG_TRACE_SOUND", 
    "DEBUG_TRACE_STACK", 
    "DSP_LOWPASS_HI", 
    "DSP_LOWPASS_LOW", 
    "DSP_SEEKSPEED", 
    "ENABLE_ENGINE_N_TRACKS", 
    "ENABLE_LS", 
    "Event", 
    "GuiGlobalSpaceID", 
    "IAppLoader", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "MASTER_VOLUME_DEFAULT", 
    "MusicControllerWWISE", 
    "PlayerEvents", 
    "ResMgr", 
    "SOUND_ENABLE_STATUS_DEFAULT", 
    "SOUND_ENABLE_STATUS_VALUES", 
    "Settings", 
    "SoftException", 
    "SoundGroups", 
    "SoundModes", 
    "TankPartNames", 
    "WWISE", 
    "Windowing", 
    "absolute_import", 
    "dependency", 
    "g_instance", 
    "g_replayEvents", 
    "i18n", 
    "lrange", 
    "total_ordering", 
    "viewitems", 
    "viewvalues"
  ]
}

### SoundGroups.CREW_GENDER_SWITCHES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT", 
    "FEMALE", 
    "GENDER_ALL", 
    "GROUP", 
    "MALE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SoundGroups.DEBUG_TRACE_EFFECTLIST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### SoundGroups.DEBUG_TRACE_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### SoundGroups.DEBUG_TRACE_STACK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### SoundGroups.DSP_LOWPASS_HI

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### SoundGroups.DSP_LOWPASS_LOW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### SoundGroups.DSP_SEEKSPEED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### SoundGroups.ENABLE_ENGINE_N_TRACKS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### SoundGroups.ENABLE_LS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### SoundGroups.GuiGlobalSpaceID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_LOADING", 
    "LOBBY", 
    "LOGIN", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SoundGroups.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SoundGroups.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.LOG_DEBUG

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

### SoundGroups.LOG_ERROR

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

### SoundGroups.LOG_WARNING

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
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### SoundGroups.MASTER_VOLUME_DEFAULT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### SoundGroups.SOUND_ENABLE_STATUS_DEFAULT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### SoundGroups.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### SoundGroups.SoundGroups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "WWgetSound", 
    "WWgetSoundCallback", 
    "WWgetSoundObject", 
    "WWgetSoundPos", 
    "_SoundGroups__onCameraChanged", 
    "_SoundGroups__onGUISpaceEntered", 
    "_SoundGroups__onReplayMute", 
    "_SoundGroups__onWindowAccessibilityChanged", 
    "applyPreferences", 
    "changePlayMode", 
    "destroy", 
    "enableAmbientAndMusic", 
    "enableArenaSounds", 
    "enableEverythingExceptGui", 
    "enableLobbySounds", 
    "enableVoiceSounds", 
    "getCameraOriented", 
    "getEnableStatus", 
    "getMasterVolume", 
    "getSound2D", 
    "getSound3D", 
    "getVolume", 
    "muffleWWISEVolume", 
    "onAvatarReady", 
    "onMusicVolumeChanged", 
    "onVolumeChanged", 
    "playCameraOriented", 
    "playSafeSound2D", 
    "playSound2D", 
    "playSoundPos", 
    "playStinger", 
    "playTrack", 
    "preloadSoundGroups", 
    "prepareMP3", 
    "restoreWWISEVolume", 
    "savePreferences", 
    "setEnableStatus", 
    "setGlobalRTPC", 
    "setMasterVolume", 
    "setState", 
    "setSwitch", 
    "setVolume", 
    "soundModes", 
    "startListeningGUISpaceChanges", 
    "stopListeningGUISpaceChanges", 
    "unloadAll"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SoundGroups.SoundGroups.WWgetSound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventName", 
      "objectName", 
      "matrix", 
      "local"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.WWgetSoundCallback

- Kind: method
- Signature: (self, eventName, objectName, matrix, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventName", 
      "objectName", 
      "matrix", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.WWgetSoundObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "objectName", 
      "matrix", 
      "local", 
      "auxSend"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "False"
    ], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.WWgetSoundPos

- Kind: method
- Signature: (self, eventName, objectName, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventName", 
      "objectName", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 810, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups._SoundGroups__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cameraName", 
      "currentVehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups._SoundGroups__onGUISpaceEntered

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups._SoundGroups__onReplayMute

- Kind: method
- Signature: (self, mute)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mute"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups._SoundGroups__onWindowAccessibilityChanged

- Kind: method
- Signature: (self, isAccessible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAccessible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.applyPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.changePlayMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.enableAmbientAndMusic

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.enableArenaSounds

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.enableEverythingExceptGui

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.enableLobbySounds

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.enableVoiceSounds

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.getCameraOriented

- Kind: method
- Signature: (self, event, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "pos"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.getEnableStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.getMasterVolume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.getSound2D

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.getSound3D

- Kind: method
- Signature: (self, node, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "node", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.getVolume

- Kind: method
- Signature: (self, categoryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "categoryName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.muffleWWISEVolume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.playCameraOriented

- Kind: method
- Signature: (self, event, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "pos"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.playSafeSound2D

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.playSound2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "checkSoundBankName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.playSoundPos

- Kind: method
- Signature: (self, event, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "pos"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.playStinger

- Kind: method
- Signature: (self, event, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.playTrack

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.preloadSoundGroups

- Kind: method
- Signature: (self, arenaName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.prepareMP3

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.restoreWWISEVolume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.savePreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.setEnableStatus

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.setGlobalRTPC

- Kind: method
- Signature: (self, rtpcName, rtpcValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rtpcName", 
      "rtpcValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.setMasterVolume

- Kind: method
- Signature: (self, volume)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "volume"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.setState

- Kind: method
- Signature: (self, stateName, stateValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateName", 
      "stateValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.setSwitch

- Kind: method
- Signature: (self, group, switch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "group", 
      "switch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.setVolume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "categoryName", 
      "volume", 
      "updatePrefs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.soundModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SoundGroups.SoundGroups"
}

### SoundGroups.SoundGroups.startListeningGUISpaceChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.stopListeningGUISpaceChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundGroups.unloadAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundGroups", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 706, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundModes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "DEFAULT_MODE_NAME", 
    "DEFAULT_NATION", 
    "MEDIA_PATH", 
    "NationalPresetDesc", 
    "SoundModeDesc", 
    "_SoundModes__MODES_FILENAME", 
    "_SoundModes__MODES_FOLDER", 
    "_SoundModes__readNationalPresets", 
    "_SoundModes__readSoundModesConfig", 
    "_SoundModes__setMode", 
    "currentMode", 
    "currentNationalPreset", 
    "modes", 
    "nationToSoundModeMapping", 
    "nationalPresets", 
    "setCurrentNation", 
    "setMode", 
    "setNationalMapping", 
    "setNationalMappingByMode", 
    "setNationalMappingByPreset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SoundGroups.SoundModes._SoundModes__readNationalPresets

- Kind: method
- Signature: (self, rootSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundModes", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rootSection"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundModes._SoundModes__readSoundModesConfig

- Kind: method
- Signature: (self, rootSection, mainNationalPresets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundModes", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rootSection", 
      "mainNationalPresets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundModes._SoundModes__setMode

- Kind: method
- Signature: (self, modeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundModes", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundModes.currentMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SoundGroups.SoundModes"
}

### SoundGroups.SoundModes.currentNationalPreset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SoundGroups.SoundModes"
}

### SoundGroups.SoundModes.modes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SoundGroups.SoundModes"
}

### SoundGroups.SoundModes.nationToSoundModeMapping

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SoundGroups.SoundModes"
}

### SoundGroups.SoundModes.nationalPresets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SoundGroups.SoundModes"
}

### SoundGroups.SoundModes.setCurrentNation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundModes", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "nation", 
      "genderSwitch"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "SWITCH_ext_vo_gender_male"
    ], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundModes.setMode

- Kind: method
- Signature: (self, modeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundModes", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundModes.setNationalMapping

- Kind: method
- Signature: (self, nationToSoundModeMapping)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundModes", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationToSoundModeMapping"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundModes.setNationalMappingByMode

- Kind: method
- Signature: (self, soundMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundModes", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.SoundModes.setNationalMappingByPreset

- Kind: method
- Signature: (self, presetName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.SoundModes", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presetName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SoundGroups.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.TankPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SoundGroups.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.TankPartNames", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "partName", 
      "isAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SoundGroups.TankPartNames", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.g_instance

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "_SoundGroups__viewPlayModeParam", 
      "type": "_WWISE.RTPCValue"
    }, 
    {
      "name": "_SoundGroups__masterVolume", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_SoundGroups__activeStingerPriority", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_SoundGroups__spaceID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SoundGroups__muffledByReplay", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_SoundGroups__handleInside", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_SoundGroups__muffledVolume", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_SoundGroups__categories", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_SoundGroups__activeStinger", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_SoundGroups__enableStatus", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SoundGroups__muffled", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_SoundGroups__activeTrack", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_SoundGroups__volumeByCategory", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_SoundGroups__handleOutside", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_SoundGroups__soundModes", 
      "type": "SoundGroups.SoundModes"
    }
  ], 
  "class": "SoundGroups.SoundGroups"
}

### SoundGroups.g_replayEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

### SoundGroups.lrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "range(stop) -> list of integers\nrange(start, stop[, step]) -> list of integers\n\nReturn a list containing an arithmetic progression of integers.\nrange(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.\nWhen step is given, it specifies the increment (or decrement).\nFor example, range(4) returns [0, 1, 2, 3].  The end point is omitted!\nThese are exactly the valid indices for a list of 4 elements.", 
    "kind": "native_callable"
  }
}

### SoundGroups.total_ordering

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/functools.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SoundGroups.viewitems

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

### SoundGroups.viewvalues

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

- SoundGroups.CREW_GENDER_SWITCHES — INHERITS → __builtin__.object (Runtime class __bases__)
- SoundGroups.GuiGlobalSpaceID — INHERITS → __builtin__.object (Runtime class __bases__)
- SoundGroups.IAppLoader — DECLARES_METHOD → SoundGroups.IAppLoader.attachCursor (Runtime class dictionary)
- SoundGroups.IAppLoader — DECLARES_METHOD → SoundGroups.IAppLoader.changeSpace (Runtime class dictionary)
- SoundGroups.IAppLoader — DECLARES_METHOD → SoundGroups.IAppLoader.createBattle (Runtime class dictionary)
- SoundGroups.IAppLoader — DECLARES_METHOD → SoundGroups.IAppLoader.createLobby (Runtime class dictionary)
- SoundGroups.IAppLoader — DECLARES_METHOD → SoundGroups.IAppLoader.destroyBattle (Runtime class dictionary)
- SoundGroups.IAppLoader — DECLARES_METHOD → SoundGroups.IAppLoader.destroyLobby (Runtime class dictionary)
- SoundGroups.IAppLoader — DECLARES_METHOD → SoundGroups.IAppLoader.detachCursor (Runtime class dictionary)
- SoundGroups.IAppLoader — DECLARES_METHOD → SoundGroups.IAppLoader.fini (Runtime class dictionary)
- SoundGroups.IAppLoader — DECLARES_METHOD → SoundGroups.IAppLoader.getApp (Runtime class dictionary)
- SoundGroups.IAppLoader — DECLARES_METHOD → SoundGroups.IAppLoader.getAppStateID (Runtime class dictionary)
- SoundGroups.IAppLoader — DECLARES_METHOD → SoundGroups.IAppLoader.getDefBattleApp (Runtime class dictionary)
- SoundGroups.IAppLoader — DECLARES_METHOD → SoundGroups.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- SoundGroups.IAppLoader — DECLARES_METHOD → SoundGroups.IAppLoader.getSpaceID (Runtime class dictionary)
- SoundGroups.IAppLoader — DECLARES_METHOD → SoundGroups.IAppLoader.getWaitingWorker (Runtime class dictionary)
- SoundGroups.IAppLoader — DECLARES_METHOD → SoundGroups.IAppLoader.handleKey (Runtime class dictionary)
- SoundGroups.IAppLoader — DECLARES_METHOD → SoundGroups.IAppLoader.init (Runtime class dictionary)
- SoundGroups.IAppLoader — DECLARES_METHOD → SoundGroups.IAppLoader.showLobby (Runtime class dictionary)
- SoundGroups.IAppLoader — DECLARES_METHOD → SoundGroups.IAppLoader.switchAccountEntity (Runtime class dictionary)
- SoundGroups.IAppLoader — DECLARES_METHOD → SoundGroups.IAppLoader.syncCursor (Runtime class dictionary)
- SoundGroups.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- SoundGroups.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.WWgetSound (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.WWgetSoundCallback (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.WWgetSoundObject (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.WWgetSoundPos (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups._SoundGroups__onCameraChanged (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups._SoundGroups__onGUISpaceEntered (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups._SoundGroups__onReplayMute (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups._SoundGroups__onWindowAccessibilityChanged (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.applyPreferences (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.changePlayMode (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.destroy (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.enableAmbientAndMusic (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.enableArenaSounds (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.enableEverythingExceptGui (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.enableLobbySounds (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.enableVoiceSounds (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.getCameraOriented (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.getEnableStatus (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.getMasterVolume (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.getSound2D (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.getSound3D (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.getVolume (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.muffleWWISEVolume (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.onAvatarReady (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.playCameraOriented (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.playSafeSound2D (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.playSound2D (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.playSoundPos (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.playStinger (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.playTrack (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.preloadSoundGroups (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.prepareMP3 (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.restoreWWISEVolume (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.savePreferences (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.setEnableStatus (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.setGlobalRTPC (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.setMasterVolume (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.setState (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.setSwitch (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.setVolume (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.startListeningGUISpaceChanges (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.stopListeningGUISpaceChanges (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_METHOD → SoundGroups.SoundGroups.unloadAll (Runtime class dictionary)
- SoundGroups.SoundGroups — DECLARES_PROPERTY → SoundGroups.SoundGroups.soundModes (Runtime property descriptor)
- SoundGroups.SoundGroups — INHERITS → __builtin__.object (Runtime class __bases__)
- SoundGroups.SoundModes — DECLARES_METHOD → SoundGroups.SoundModes._SoundModes__readNationalPresets (Runtime class dictionary)
- SoundGroups.SoundModes — DECLARES_METHOD → SoundGroups.SoundModes._SoundModes__readSoundModesConfig (Runtime class dictionary)
- SoundGroups.SoundModes — DECLARES_METHOD → SoundGroups.SoundModes._SoundModes__setMode (Runtime class dictionary)
- SoundGroups.SoundModes — DECLARES_METHOD → SoundGroups.SoundModes.setCurrentNation (Runtime class dictionary)
- SoundGroups.SoundModes — DECLARES_METHOD → SoundGroups.SoundModes.setMode (Runtime class dictionary)
- SoundGroups.SoundModes — DECLARES_METHOD → SoundGroups.SoundModes.setNationalMapping (Runtime class dictionary)
- SoundGroups.SoundModes — DECLARES_METHOD → SoundGroups.SoundModes.setNationalMappingByMode (Runtime class dictionary)
- SoundGroups.SoundModes — DECLARES_METHOD → SoundGroups.SoundModes.setNationalMappingByPreset (Runtime class dictionary)
- SoundGroups.SoundModes — DECLARES_PROPERTY → SoundGroups.SoundModes.currentMode (Runtime property descriptor)
- SoundGroups.SoundModes — DECLARES_PROPERTY → SoundGroups.SoundModes.currentNationalPreset (Runtime property descriptor)
- SoundGroups.SoundModes — DECLARES_PROPERTY → SoundGroups.SoundModes.modes (Runtime property descriptor)
- SoundGroups.SoundModes — DECLARES_PROPERTY → SoundGroups.SoundModes.nationToSoundModeMapping (Runtime property descriptor)
- SoundGroups.SoundModes — DECLARES_PROPERTY → SoundGroups.SoundModes.nationalPresets (Runtime property descriptor)
- SoundGroups.SoundModes — INHERITS → __builtin__.object (Runtime class __bases__)
- SoundGroups.TankPartNames — DECLARES_METHOD → SoundGroups.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- SoundGroups.TankPartNames — DECLARES_METHOD → SoundGroups.TankPartNames.getIdx (Runtime class dictionary)
- SoundGroups.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- SoundGroups — EXPOSES_RUNTIME_INSTANCE → ReplayEvents._ReplayEvents (Instance found in module global namespace)
- SoundGroups — EXPOSES_RUNTIME_INSTANCE → SoundGroups.SoundGroups (Instance found in module global namespace)
- SoundGroups — IMPORTS → BigWorld (Runtime module namespace reference)
- SoundGroups — IMPORTS → Event (Runtime module namespace reference)
- SoundGroups — IMPORTS → MusicControllerWWISE (Runtime module namespace reference)
- SoundGroups — IMPORTS → PlayerEvents (Runtime module namespace reference)
- SoundGroups — IMPORTS → ResMgr (Runtime module namespace reference)
- SoundGroups — IMPORTS → Settings (Runtime module namespace reference)
- SoundGroups — IMPORTS → WWISE (Runtime module namespace reference)
- SoundGroups — IMPORTS → Windowing (Runtime module namespace reference)
- SoundGroups — IMPORTS → helpers.dependency (Runtime module namespace reference)
- SoundGroups — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:36Z | runtime_introspection | Read-only REPL inventory: 105 symbols and 97 relationships.
