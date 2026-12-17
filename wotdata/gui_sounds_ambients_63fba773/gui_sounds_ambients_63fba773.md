# gui.sounds.ambients runtime API

- Module: gui.sounds.ambients
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:05Z
- Symbols: 231
- Resources: 0

## Runtime symbols

### gui.sounds.ambients

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "BattleLoadingSpaceEnv", 
    "BattleMattersSoundEnv", 
    "BattleQueueEnv", 
    "BattleResultsEnv", 
    "BattleSpaceEnv", 
    "EmptySound", 
    "EmptySpaceEnv", 
    "Event", 
    "GuiAmbientsCtrl", 
    "GuiGlobalSpaceID", 
    "HangarOverlayEnv", 
    "IAppLoader", 
    "IArenaPeriodController", 
    "IBattleSessionProvider", 
    "IGuiLoader", 
    "IHangarSpace", 
    "LobbySpaceEnv", 
    "LobbySubViewEnv", 
    "LoginSpaceEnv", 
    "MarathonPageSoundEnv", 
    "MissionsCategoriesSoundEnv", 
    "MissionsEventsSoundEnv", 
    "MissionsPremiumSoundEnv", 
    "ModalWindowEnv", 
    "NoAmbient", 
    "NoMusic", 
    "Notifiable", 
    "PLAYING_SOUND_CHECK_PERIOD", 
    "POP_UP_CRITERIA", 
    "PeriodicNotifier", 
    "SOUND_DEBUG", 
    "ShopEnv", 
    "SoundEnv", 
    "SoundEvent", 
    "SoundFilters", 
    "ViewStatus", 
    "WinStatus", 
    "WindowFlags", 
    "WindowLayer", 
    "WindowViewMeta", 
    "_MC", 
    "_PERIOD", 
    "_getGFViewSoundEnv", 
    "_getViewSoundEnv", 
    "defaultdict", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "sf_lobby", 
    "snd_filters"
  ]
}

### gui.sounds.ambients.BattleLoadingSpaceEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.sounds.ambients.BattleMattersSoundEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.sounds.ambients.BattleQueueEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.sounds.ambients.BattleResultsEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_clearMusicEvent", 
    "_getLastWinStatus", 
    "_onMusicFinished", 
    "_sounds", 
    "sessionProvider", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.sounds.ambients.BattleResultsEnv._clearMusicEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.BattleResultsEnv._getLastWinStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.BattleResultsEnv._onMusicFinished

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCompleted"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.BattleResultsEnv.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.BattleResultsEnv.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.BattleSpaceEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_setAfterBattleAmbient", 
    "_setBattleAmbient", 
    "_updateBattleAmbient", 
    "invalidatePeriodInfo", 
    "sessionProvider", 
    "setPeriodInfo", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.SoundEnv", 
    "gui.battle_control.arena_info.interfaces.IArenaPeriodController"
  ]
}

### gui.sounds.ambients.BattleSpaceEnv._setAfterBattleAmbient

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.BattleSpaceEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.BattleSpaceEnv._setBattleAmbient

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.BattleSpaceEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.BattleSpaceEnv._updateBattleAmbient

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.BattleSpaceEnv", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.BattleSpaceEnv.invalidatePeriodInfo

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.BattleSpaceEnv", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "period", 
      "endTime", 
      "length", 
      "additionalInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.BattleSpaceEnv.setPeriodInfo

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.BattleSpaceEnv", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "period", 
      "endTime", 
      "length", 
      "additionalInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.BattleSpaceEnv.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.BattleSpaceEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.BattleSpaceEnv.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.BattleSpaceEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.EmptySound

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isPlaying", 
    "setParam", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.SoundEvent"
  ]
}

### gui.sounds.ambients.EmptySound.isPlaying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.EmptySound", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.EmptySound.setParam

- Kind: method
- Signature: (self, paramName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.EmptySound", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paramName", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.EmptySound.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.EmptySound", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.EmptySound.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.EmptySound", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.EmptySpaceEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.sounds.ambients.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.sounds.ambients.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.GuiAmbientsCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_GuiAmbientsCtrl__onAmbientChanged", 
    "_GuiAmbientsCtrl__onEnvChangeRequested", 
    "_GuiAmbientsCtrl__onGUISpaceEntered", 
    "_GuiAmbientsCtrl__onGUISpaceLeft", 
    "_GuiAmbientsCtrl__onSpaceChanged", 
    "_GuiAmbientsCtrl__onViewDisposed", 
    "_GuiAmbientsCtrl__onViewLoaded", 
    "_GuiAmbientsCtrl__onWindowStatusChanged", 
    "_GuiAmbientsCtrl__registerGFSoundEnv", 
    "_GuiAmbientsCtrl__registerScaleformSoundEnv", 
    "_GuiAmbientsCtrl__removeGFSoundEnv", 
    "_GuiAmbientsCtrl__removeScaleformSoundEnv", 
    "_buildSoundEnv", 
    "_clearSoundEnv", 
    "_restartSounds", 
    "_spaces", 
    "app", 
    "appLoader", 
    "fini", 
    "guiLoader", 
    "hangarSpace", 
    "init", 
    "setEnvForSpace", 
    "start", 
    "stop", 
    "stopAllSounds"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onAmbientChanged

- Kind: method
- Signature: (self, ambient)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ambient"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onEnvChangeRequested

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onGUISpaceEntered

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaceID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onGUISpaceLeft

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaceID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onSpaceChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 786, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onViewDisposed

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onViewLoaded

- Kind: method
- Signature: (self, view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 717, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "newStatus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__registerGFSoundEnv

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__registerScaleformSoundEnv

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__removeGFSoundEnv

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__removeScaleformSoundEnv

- Kind: method
- Signature: (self, view, uniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "view", 
      "uniqueName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.GuiAmbientsCtrl._buildSoundEnv

- Kind: method
- Signature: (self, soundEnvClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundEnvClass"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.GuiAmbientsCtrl._clearSoundEnv

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "env", 
      "view"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.GuiAmbientsCtrl._restartSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.GuiAmbientsCtrl.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl"
}

### gui.sounds.ambients.GuiAmbientsCtrl.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.GuiAmbientsCtrl.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.GuiAmbientsCtrl.setEnvForSpace

- Kind: method
- Signature: (self, spaceID, newEnv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "spaceID", 
      "newEnv"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.GuiAmbientsCtrl.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.GuiAmbientsCtrl.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.GuiAmbientsCtrl.stopAllSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.GuiAmbientsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.GuiGlobalSpaceID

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

### gui.sounds.ambients.HangarOverlayEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.sounds.ambients.IAppLoader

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

### gui.sounds.ambients.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IAppLoader", 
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

### gui.sounds.ambients.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IAppLoader", 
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

### gui.sounds.ambients.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IAppLoader", 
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

### gui.sounds.ambients.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IAppLoader", 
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

### gui.sounds.ambients.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IAppLoader", 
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

### gui.sounds.ambients.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IAppLoader", 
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

### gui.sounds.ambients.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IAppLoader", 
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

### gui.sounds.ambients.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IAppLoader", 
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

### gui.sounds.ambients.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IAppLoader", 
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

### gui.sounds.ambients.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IAppLoader", 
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

### gui.sounds.ambients.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IAppLoader", 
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

### gui.sounds.ambients.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IAppLoader", 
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

### gui.sounds.ambients.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IAppLoader", 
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

### gui.sounds.ambients.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IAppLoader", 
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

### gui.sounds.ambients.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IAppLoader", 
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

### gui.sounds.ambients.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IAppLoader", 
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

### gui.sounds.ambients.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IAppLoader", 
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

### gui.sounds.ambients.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IAppLoader", 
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

### gui.sounds.ambients.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IAppLoader", 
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

### gui.sounds.ambients.IArenaPeriodController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getCtrlScope", 
    "invalidatePeriodInfo", 
    "setPeriodInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

### gui.sounds.ambients.IArenaPeriodController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IArenaPeriodController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IArenaPeriodController.invalidatePeriodInfo

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IArenaPeriodController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "period", 
      "endTime", 
      "length", 
      "additionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IArenaPeriodController.setPeriodInfo

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IArenaPeriodController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "period", 
      "endTime", 
      "length", 
      "additionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IBattleSessionProvider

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

### gui.sounds.ambients.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

### gui.sounds.ambients.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

### gui.sounds.ambients.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

### gui.sounds.ambients.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

### gui.sounds.ambients.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

### gui.sounds.ambients.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider"
}

### gui.sounds.ambients.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IBattleSessionProvider", 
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

### gui.sounds.ambients.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.ambients.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IGuiLoader"
}

### gui.sounds.ambients.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IGuiLoader"
}

### gui.sounds.ambients.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IGuiLoader"
}

### gui.sounds.ambients.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IGuiLoader"
}

### gui.sounds.ambients.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IGuiLoader"
}

### gui.sounds.ambients.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IGuiLoader"
}

### gui.sounds.ambients.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IGuiLoader"
}

### gui.sounds.ambients.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IGuiLoader"
}

### gui.sounds.ambients.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IGuiLoader"
}

### gui.sounds.ambients.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.ambients.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

### gui.sounds.ambients.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

### gui.sounds.ambients.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

### gui.sounds.ambients.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

### gui.sounds.ambients.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

### gui.sounds.ambients.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

### gui.sounds.ambients.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

### gui.sounds.ambients.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

### gui.sounds.ambients.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

### gui.sounds.ambients.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.sounds.ambients.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

### gui.sounds.ambients.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.ambients.IHangarSpace"
}

### gui.sounds.ambients.LobbySpaceEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_onMusicFinished", 
    "restart", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.sounds.ambients.LobbySpaceEnv._onMusicFinished

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.LobbySpaceEnv", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCompleted"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.LobbySpaceEnv.restart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.LobbySpaceEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.LobbySpaceEnv.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.LobbySpaceEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.LobbySubViewEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.sounds.ambients.LoginSpaceEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.sounds.ambients.MarathonPageSoundEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.sounds.ambients.MissionsCategoriesSoundEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.sounds.ambients.MissionsEventsSoundEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.sounds.ambients.MissionsPremiumSoundEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.sounds.ambients.ModalWindowEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.sounds.ambients.NoAmbient

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isEmpty", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.EmptySound"
  ]
}

### gui.sounds.ambients.NoAmbient.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.NoAmbient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.NoAmbient.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.NoAmbient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.NoAmbient.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.NoAmbient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.NoMusic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isEmpty", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.EmptySound"
  ]
}

### gui.sounds.ambients.NoMusic.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.NoMusic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.NoMusic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.NoMusic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.NoMusic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.NoMusic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.ambients.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.Notifiable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.sounds.ambients.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.PLAYING_SOUND_CHECK_PERIOD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.sounds.ambients.POP_UP_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.ambients.PeriodicNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.sounds.ambients.PeriodicNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.PeriodicNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.SOUND_DEBUG

- Kind: function
- Signature: (msg, *kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/sound_utils.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.sounds.ambients.ShopEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.sounds.ambients.SoundEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_onChanged", 
    "_setAmbientParam", 
    "_setMusicParam", 
    "getAmbientEvent", 
    "getFilters", 
    "getMusicEvent", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.ambients.SoundEnv._onChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.SoundEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.SoundEnv._setAmbientParam

- Kind: method
- Signature: (self, paramName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.SoundEnv", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paramName", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.SoundEnv._setMusicParam

- Kind: method
- Signature: (self, paramName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.SoundEnv", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paramName", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.SoundEnv.getAmbientEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.SoundEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.SoundEnv.getFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.SoundEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.SoundEnv.getMusicEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.SoundEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.SoundEnv.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.SoundEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.SoundEnv.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.SoundEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.SoundEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_doStop", 
    "_getNotificationDelta", 
    "_onCheckAmbientNotification", 
    "clear", 
    "clearParams", 
    "getID", 
    "isCompleted", 
    "isEmpty", 
    "isPlaying", 
    "setParam", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### gui.sounds.ambients.SoundEvent._doStop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.SoundEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notify"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.SoundEvent._getNotificationDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.SoundEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.SoundEvent._onCheckAmbientNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.SoundEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.SoundEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.SoundEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.SoundEvent.clearParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.SoundEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.SoundEvent.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.SoundEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.SoundEvent.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.SoundEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.SoundEvent.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.SoundEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.SoundEvent.isPlaying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.SoundEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.SoundEvent.setParam

- Kind: method
- Signature: (self, paramName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.SoundEvent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paramName", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.SoundEvent.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.SoundEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.SoundEvent.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.SoundEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.SoundFilters

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "EMPTY", 
    "FILTERED_HANGAR", 
    "FORT_FILTER", 
    "HANGAR_OVERLAY", 
    "HANGAR_PLACE_TASKS_BATTLE_MATTERS", 
    "HANGAR_PLACE_TASKS_DAILY", 
    "HANGAR_PLACE_TASKS_EVENTS", 
    "HANGAR_PLACE_TASKS_MISSIONS", 
    "MARATHON_FILTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.sounds.ambients.ViewStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.sounds.ambients.WinStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DRAW", 
    "LOSE", 
    "WIN", 
    "empty", 
    "fromWinnerTeam", 
    "getStatus", 
    "isDraw", 
    "isLose", 
    "isValid", 
    "isWin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.ambients.WinStatus.empty

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.WinStatus.fromWinnerTeam

- Kind: method
- Signature: (cls, winnerTeam, isAlly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.WinStatus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "winnerTeam", 
      "isAlly"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.WinStatus.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.WinStatus.isDraw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.WinStatus.isLose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.WinStatus.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.WinStatus.isWin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.WindowFlags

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

### gui.sounds.ambients.WindowLayer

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

### gui.sounds.ambients.WindowViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_getGeometryS", 
    "as_setGeometryS", 
    "onSourceLoaded", 
    "onTryClosing", 
    "onWindowMinimize"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta"
  ]
}

### gui.sounds.ambients.WindowViewMeta.as_getGeometryS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.WindowViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WindowViewMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.WindowViewMeta.as_setGeometryS

- Kind: method
- Signature: (self, x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.WindowViewMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "width", 
      "height"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WindowViewMeta.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.WindowViewMeta.onSourceLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.WindowViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WindowViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.WindowViewMeta.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.WindowViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WindowViewMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.WindowViewMeta.onWindowMinimize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.ambients.WindowViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WindowViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients._PERIOD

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

### gui.sounds.ambients._getGFViewSoundEnv

- Kind: function
- Signature: (viewImplAdaptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "viewImplAdaptor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients._getViewSoundEnv

- Kind: function
- Signature: (view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "view"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.ambients.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.sounds.ambients.sf_lobby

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.sounds.ambients.BattleLoadingSpaceEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.BattleMattersSoundEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.BattleQueueEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.BattleResultsEnv — DECLARES_METHOD → gui.sounds.ambients.BattleResultsEnv._clearMusicEvent (Runtime class dictionary)
- gui.sounds.ambients.BattleResultsEnv — DECLARES_METHOD → gui.sounds.ambients.BattleResultsEnv._getLastWinStatus (Runtime class dictionary)
- gui.sounds.ambients.BattleResultsEnv — DECLARES_METHOD → gui.sounds.ambients.BattleResultsEnv._onMusicFinished (Runtime class dictionary)
- gui.sounds.ambients.BattleResultsEnv — DECLARES_METHOD → gui.sounds.ambients.BattleResultsEnv.start (Runtime class dictionary)
- gui.sounds.ambients.BattleResultsEnv — DECLARES_METHOD → gui.sounds.ambients.BattleResultsEnv.stop (Runtime class dictionary)
- gui.sounds.ambients.BattleResultsEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.BattleSpaceEnv — DECLARES_METHOD → gui.sounds.ambients.BattleSpaceEnv._setAfterBattleAmbient (Runtime class dictionary)
- gui.sounds.ambients.BattleSpaceEnv — DECLARES_METHOD → gui.sounds.ambients.BattleSpaceEnv._setBattleAmbient (Runtime class dictionary)
- gui.sounds.ambients.BattleSpaceEnv — DECLARES_METHOD → gui.sounds.ambients.BattleSpaceEnv._updateBattleAmbient (Runtime class dictionary)
- gui.sounds.ambients.BattleSpaceEnv — DECLARES_METHOD → gui.sounds.ambients.BattleSpaceEnv.invalidatePeriodInfo (Runtime class dictionary)
- gui.sounds.ambients.BattleSpaceEnv — DECLARES_METHOD → gui.sounds.ambients.BattleSpaceEnv.setPeriodInfo (Runtime class dictionary)
- gui.sounds.ambients.BattleSpaceEnv — DECLARES_METHOD → gui.sounds.ambients.BattleSpaceEnv.start (Runtime class dictionary)
- gui.sounds.ambients.BattleSpaceEnv — DECLARES_METHOD → gui.sounds.ambients.BattleSpaceEnv.stop (Runtime class dictionary)
- gui.sounds.ambients.BattleSpaceEnv — INHERITS → gui.battle_control.arena_info.interfaces.IArenaPeriodController (Runtime class __bases__)
- gui.sounds.ambients.BattleSpaceEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.EmptySound — DECLARES_METHOD → gui.sounds.ambients.EmptySound.isPlaying (Runtime class dictionary)
- gui.sounds.ambients.EmptySound — DECLARES_METHOD → gui.sounds.ambients.EmptySound.setParam (Runtime class dictionary)
- gui.sounds.ambients.EmptySound — DECLARES_METHOD → gui.sounds.ambients.EmptySound.start (Runtime class dictionary)
- gui.sounds.ambients.EmptySound — DECLARES_METHOD → gui.sounds.ambients.EmptySound.stop (Runtime class dictionary)
- gui.sounds.ambients.EmptySound — INHERITS → gui.sounds.ambients.SoundEvent (Runtime class __bases__)
- gui.sounds.ambients.EmptySpaceEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.Event — DECLARES_METHOD → gui.sounds.ambients.Event.clear (Runtime class dictionary)
- gui.sounds.ambients.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onAmbientChanged (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onEnvChangeRequested (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onGUISpaceEntered (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onGUISpaceLeft (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onSpaceChanged (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onViewDisposed (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onViewLoaded (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__onWindowStatusChanged (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__registerGFSoundEnv (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__registerScaleformSoundEnv (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__removeGFSoundEnv (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.ambients.GuiAmbientsCtrl._GuiAmbientsCtrl__removeScaleformSoundEnv (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.ambients.GuiAmbientsCtrl._buildSoundEnv (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.ambients.GuiAmbientsCtrl._clearSoundEnv (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.ambients.GuiAmbientsCtrl._restartSounds (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.ambients.GuiAmbientsCtrl.fini (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.ambients.GuiAmbientsCtrl.init (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.ambients.GuiAmbientsCtrl.setEnvForSpace (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.ambients.GuiAmbientsCtrl.start (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.ambients.GuiAmbientsCtrl.stop (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.ambients.GuiAmbientsCtrl.stopAllSounds (Runtime class dictionary)
- gui.sounds.ambients.GuiAmbientsCtrl — DECLARES_PROPERTY → gui.sounds.ambients.GuiAmbientsCtrl.app (Runtime property descriptor)
- gui.sounds.ambients.GuiAmbientsCtrl — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.ambients.GuiGlobalSpaceID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.ambients.HangarOverlayEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.IAppLoader — DECLARES_METHOD → gui.sounds.ambients.IAppLoader.attachCursor (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader — DECLARES_METHOD → gui.sounds.ambients.IAppLoader.changeSpace (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader — DECLARES_METHOD → gui.sounds.ambients.IAppLoader.createBattle (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader — DECLARES_METHOD → gui.sounds.ambients.IAppLoader.createLobby (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader — DECLARES_METHOD → gui.sounds.ambients.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader — DECLARES_METHOD → gui.sounds.ambients.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader — DECLARES_METHOD → gui.sounds.ambients.IAppLoader.detachCursor (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader — DECLARES_METHOD → gui.sounds.ambients.IAppLoader.fini (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader — DECLARES_METHOD → gui.sounds.ambients.IAppLoader.getApp (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader — DECLARES_METHOD → gui.sounds.ambients.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader — DECLARES_METHOD → gui.sounds.ambients.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader — DECLARES_METHOD → gui.sounds.ambients.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader — DECLARES_METHOD → gui.sounds.ambients.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader — DECLARES_METHOD → gui.sounds.ambients.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader — DECLARES_METHOD → gui.sounds.ambients.IAppLoader.handleKey (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader — DECLARES_METHOD → gui.sounds.ambients.IAppLoader.init (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader — DECLARES_METHOD → gui.sounds.ambients.IAppLoader.showLobby (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader — DECLARES_METHOD → gui.sounds.ambients.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader — DECLARES_METHOD → gui.sounds.ambients.IAppLoader.syncCursor (Runtime class dictionary)
- gui.sounds.ambients.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.ambients.IArenaPeriodController — DECLARES_METHOD → gui.sounds.ambients.IArenaPeriodController.getCtrlScope (Runtime class dictionary)
- gui.sounds.ambients.IArenaPeriodController — DECLARES_METHOD → gui.sounds.ambients.IArenaPeriodController.invalidatePeriodInfo (Runtime class dictionary)
- gui.sounds.ambients.IArenaPeriodController — DECLARES_METHOD → gui.sounds.ambients.IArenaPeriodController.setPeriodInfo (Runtime class dictionary)
- gui.sounds.ambients.IArenaPeriodController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.start (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_METHOD → gui.sounds.ambients.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_PROPERTY → gui.sounds.ambients.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_PROPERTY → gui.sounds.ambients.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_PROPERTY → gui.sounds.ambients.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_PROPERTY → gui.sounds.ambients.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_PROPERTY → gui.sounds.ambients.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.sounds.ambients.IBattleSessionProvider — DECLARES_PROPERTY → gui.sounds.ambients.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.sounds.ambients.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.ambients.IGuiLoader — DECLARES_METHOD → gui.sounds.ambients.IGuiLoader.fini (Runtime class dictionary)
- gui.sounds.ambients.IGuiLoader — DECLARES_METHOD → gui.sounds.ambients.IGuiLoader.init (Runtime class dictionary)
- gui.sounds.ambients.IGuiLoader — DECLARES_PROPERTY → gui.sounds.ambients.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.sounds.ambients.IGuiLoader — DECLARES_PROPERTY → gui.sounds.ambients.IGuiLoader.formatters (Runtime property descriptor)
- gui.sounds.ambients.IGuiLoader — DECLARES_PROPERTY → gui.sounds.ambients.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.sounds.ambients.IGuiLoader — DECLARES_PROPERTY → gui.sounds.ambients.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.sounds.ambients.IGuiLoader — DECLARES_PROPERTY → gui.sounds.ambients.IGuiLoader.scale (Runtime property descriptor)
- gui.sounds.ambients.IGuiLoader — DECLARES_PROPERTY → gui.sounds.ambients.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.sounds.ambients.IGuiLoader — DECLARES_PROPERTY → gui.sounds.ambients.IGuiLoader.tutorial (Runtime property descriptor)
- gui.sounds.ambients.IGuiLoader — DECLARES_PROPERTY → gui.sounds.ambients.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.sounds.ambients.IGuiLoader — DECLARES_PROPERTY → gui.sounds.ambients.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.sounds.ambients.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.ambients.IHangarSpace — DECLARES_METHOD → gui.sounds.ambients.IHangarSpace.destroy (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace — DECLARES_METHOD → gui.sounds.ambients.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace — DECLARES_METHOD → gui.sounds.ambients.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace — DECLARES_METHOD → gui.sounds.ambients.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace — DECLARES_METHOD → gui.sounds.ambients.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace — DECLARES_METHOD → gui.sounds.ambients.IHangarSpace.init (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace — DECLARES_METHOD → gui.sounds.ambients.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace — DECLARES_METHOD → gui.sounds.ambients.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace — DECLARES_METHOD → gui.sounds.ambients.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace — DECLARES_METHOD → gui.sounds.ambients.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace — DECLARES_METHOD → gui.sounds.ambients.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace — DECLARES_METHOD → gui.sounds.ambients.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace — DECLARES_METHOD → gui.sounds.ambients.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace — DECLARES_METHOD → gui.sounds.ambients.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace — DECLARES_METHOD → gui.sounds.ambients.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace — DECLARES_METHOD → gui.sounds.ambients.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace — DECLARES_METHOD → gui.sounds.ambients.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace — DECLARES_METHOD → gui.sounds.ambients.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace — DECLARES_METHOD → gui.sounds.ambients.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace — DECLARES_METHOD → gui.sounds.ambients.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.sounds.ambients.IHangarSpace — DECLARES_PROPERTY → gui.sounds.ambients.IHangarSpace.inited (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace — DECLARES_PROPERTY → gui.sounds.ambients.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace — DECLARES_PROPERTY → gui.sounds.ambients.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace — DECLARES_PROPERTY → gui.sounds.ambients.IHangarSpace.isPremium (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace — DECLARES_PROPERTY → gui.sounds.ambients.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace — DECLARES_PROPERTY → gui.sounds.ambients.IHangarSpace.space (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace — DECLARES_PROPERTY → gui.sounds.ambients.IHangarSpace.spaceID (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace — DECLARES_PROPERTY → gui.sounds.ambients.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace — DECLARES_PROPERTY → gui.sounds.ambients.IHangarSpace.spacePath (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace — DECLARES_PROPERTY → gui.sounds.ambients.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace — DECLARES_PROPERTY → gui.sounds.ambients.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.sounds.ambients.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.ambients.LobbySpaceEnv — DECLARES_METHOD → gui.sounds.ambients.LobbySpaceEnv._onMusicFinished (Runtime class dictionary)
- gui.sounds.ambients.LobbySpaceEnv — DECLARES_METHOD → gui.sounds.ambients.LobbySpaceEnv.restart (Runtime class dictionary)
- gui.sounds.ambients.LobbySpaceEnv — DECLARES_METHOD → gui.sounds.ambients.LobbySpaceEnv.stop (Runtime class dictionary)
- gui.sounds.ambients.LobbySpaceEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.LobbySubViewEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.LoginSpaceEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.MarathonPageSoundEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.MissionsCategoriesSoundEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.MissionsEventsSoundEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.MissionsPremiumSoundEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.ModalWindowEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.NoAmbient — DECLARES_METHOD → gui.sounds.ambients.NoAmbient.isEmpty (Runtime class dictionary)
- gui.sounds.ambients.NoAmbient — DECLARES_METHOD → gui.sounds.ambients.NoAmbient.start (Runtime class dictionary)
- gui.sounds.ambients.NoAmbient — DECLARES_METHOD → gui.sounds.ambients.NoAmbient.stop (Runtime class dictionary)
- gui.sounds.ambients.NoAmbient — INHERITS → gui.sounds.ambients.EmptySound (Runtime class __bases__)
- gui.sounds.ambients.NoMusic — DECLARES_METHOD → gui.sounds.ambients.NoMusic.isEmpty (Runtime class dictionary)
- gui.sounds.ambients.NoMusic — DECLARES_METHOD → gui.sounds.ambients.NoMusic.start (Runtime class dictionary)
- gui.sounds.ambients.NoMusic — DECLARES_METHOD → gui.sounds.ambients.NoMusic.stop (Runtime class dictionary)
- gui.sounds.ambients.NoMusic — INHERITS → gui.sounds.ambients.EmptySound (Runtime class __bases__)
- gui.sounds.ambients.Notifiable — DECLARES_METHOD → gui.sounds.ambients.Notifiable.addNotificator (Runtime class dictionary)
- gui.sounds.ambients.Notifiable — DECLARES_METHOD → gui.sounds.ambients.Notifiable.addNotificators (Runtime class dictionary)
- gui.sounds.ambients.Notifiable — DECLARES_METHOD → gui.sounds.ambients.Notifiable.clearNotification (Runtime class dictionary)
- gui.sounds.ambients.Notifiable — DECLARES_METHOD → gui.sounds.ambients.Notifiable.startNotification (Runtime class dictionary)
- gui.sounds.ambients.Notifiable — DECLARES_METHOD → gui.sounds.ambients.Notifiable.stopNotification (Runtime class dictionary)
- gui.sounds.ambients.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.ambients.POP_UP_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.ambients.PeriodicNotifier — DECLARES_METHOD → gui.sounds.ambients.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.sounds.ambients.PeriodicNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.sounds.ambients.ShopEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.sounds.ambients.SoundEnv — DECLARES_METHOD → gui.sounds.ambients.SoundEnv._onChanged (Runtime class dictionary)
- gui.sounds.ambients.SoundEnv — DECLARES_METHOD → gui.sounds.ambients.SoundEnv._setAmbientParam (Runtime class dictionary)
- gui.sounds.ambients.SoundEnv — DECLARES_METHOD → gui.sounds.ambients.SoundEnv._setMusicParam (Runtime class dictionary)
- gui.sounds.ambients.SoundEnv — DECLARES_METHOD → gui.sounds.ambients.SoundEnv.getAmbientEvent (Runtime class dictionary)
- gui.sounds.ambients.SoundEnv — DECLARES_METHOD → gui.sounds.ambients.SoundEnv.getFilters (Runtime class dictionary)
- gui.sounds.ambients.SoundEnv — DECLARES_METHOD → gui.sounds.ambients.SoundEnv.getMusicEvent (Runtime class dictionary)
- gui.sounds.ambients.SoundEnv — DECLARES_METHOD → gui.sounds.ambients.SoundEnv.start (Runtime class dictionary)
- gui.sounds.ambients.SoundEnv — DECLARES_METHOD → gui.sounds.ambients.SoundEnv.stop (Runtime class dictionary)
- gui.sounds.ambients.SoundEnv — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.ambients.SoundEvent — DECLARES_METHOD → gui.sounds.ambients.SoundEvent._doStop (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent — DECLARES_METHOD → gui.sounds.ambients.SoundEvent._getNotificationDelta (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent — DECLARES_METHOD → gui.sounds.ambients.SoundEvent._onCheckAmbientNotification (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent — DECLARES_METHOD → gui.sounds.ambients.SoundEvent.clear (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent — DECLARES_METHOD → gui.sounds.ambients.SoundEvent.clearParams (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent — DECLARES_METHOD → gui.sounds.ambients.SoundEvent.getID (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent — DECLARES_METHOD → gui.sounds.ambients.SoundEvent.isCompleted (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent — DECLARES_METHOD → gui.sounds.ambients.SoundEvent.isEmpty (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent — DECLARES_METHOD → gui.sounds.ambients.SoundEvent.isPlaying (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent — DECLARES_METHOD → gui.sounds.ambients.SoundEvent.setParam (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent — DECLARES_METHOD → gui.sounds.ambients.SoundEvent.start (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent — DECLARES_METHOD → gui.sounds.ambients.SoundEvent.stop (Runtime class dictionary)
- gui.sounds.ambients.SoundEvent — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.sounds.ambients.SoundFilters — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.sounds.ambients.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.sounds.ambients.WinStatus — DECLARES_METHOD → gui.sounds.ambients.WinStatus.empty (Runtime class dictionary)
- gui.sounds.ambients.WinStatus — DECLARES_METHOD → gui.sounds.ambients.WinStatus.fromWinnerTeam (Runtime class dictionary)
- gui.sounds.ambients.WinStatus — DECLARES_METHOD → gui.sounds.ambients.WinStatus.getStatus (Runtime class dictionary)
- gui.sounds.ambients.WinStatus — DECLARES_METHOD → gui.sounds.ambients.WinStatus.isDraw (Runtime class dictionary)
- gui.sounds.ambients.WinStatus — DECLARES_METHOD → gui.sounds.ambients.WinStatus.isLose (Runtime class dictionary)
- gui.sounds.ambients.WinStatus — DECLARES_METHOD → gui.sounds.ambients.WinStatus.isValid (Runtime class dictionary)
- gui.sounds.ambients.WinStatus — DECLARES_METHOD → gui.sounds.ambients.WinStatus.isWin (Runtime class dictionary)
- gui.sounds.ambients.WinStatus — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.ambients.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.sounds.ambients.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.sounds.ambients.WindowViewMeta — DECLARES_METHOD → gui.sounds.ambients.WindowViewMeta.as_getGeometryS (Runtime class dictionary)
- gui.sounds.ambients.WindowViewMeta — DECLARES_METHOD → gui.sounds.ambients.WindowViewMeta.as_setGeometryS (Runtime class dictionary)
- gui.sounds.ambients.WindowViewMeta — DECLARES_METHOD → gui.sounds.ambients.WindowViewMeta.onSourceLoaded (Runtime class dictionary)
- gui.sounds.ambients.WindowViewMeta — DECLARES_METHOD → gui.sounds.ambients.WindowViewMeta.onTryClosing (Runtime class dictionary)
- gui.sounds.ambients.WindowViewMeta — DECLARES_METHOD → gui.sounds.ambients.WindowViewMeta.onWindowMinimize (Runtime class dictionary)
- gui.sounds.ambients.WindowViewMeta — INHERITS → gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta (Runtime class __bases__)
- gui.sounds.ambients.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.sounds.ambients.sf_lobby — INHERITS → gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.sounds.ambients — IMPORTS → MusicControllerWWISE (Runtime module namespace reference)
- gui.sounds.ambients — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.sounds.ambients — IMPORTS → gui.sounds.filters (Runtime module namespace reference)
- gui.sounds.ambients — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:05Z | runtime_introspection | Read-only REPL inventory: 231 symbols and 230 relationships.
