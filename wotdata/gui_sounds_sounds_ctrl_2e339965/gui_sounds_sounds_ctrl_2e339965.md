# gui.sounds.sounds_ctrl runtime API

- Module: gui.sounds.sounds_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:12Z
- Symbols: 77
- Resources: 0

## Runtime symbols

### gui.sounds.sounds_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "EnabledStatus", 
    "GuiAmbientsCtrl", 
    "IGameSessionController", 
    "IItemsCache", 
    "ISoundsController", 
    "SOUND_DEBUG", 
    "SoundGroups", 
    "SoundsController", 
    "_MC", 
    "dependency", 
    "getCurrentSoundSystem", 
    "weakref"
  ]
}

### gui.sounds.sounds_ctrl.EnabledStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED_BY_USER", 
    "ENABLED_DEFAULT", 
    "isEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.sounds_ctrl.EnabledStatus.isEnabled

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.EnabledStatus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/sound_constants.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl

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

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onAmbientChanged

- Kind: method
- Signature: (self, ambient)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl", 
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

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onEnvChangeRequested

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl", 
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

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onGUISpaceEntered

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl", 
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

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onGUISpaceLeft

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl", 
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

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onSpaceChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl", 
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

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onViewDisposed

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl", 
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

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onViewLoaded

- Kind: method
- Signature: (self, view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl", 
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

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl", 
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

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__registerGFSoundEnv

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl", 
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

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__registerScaleformSoundEnv

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl", 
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

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__removeGFSoundEnv

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl", 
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

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__removeScaleformSoundEnv

- Kind: method
- Signature: (self, view, uniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl", 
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

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._buildSoundEnv

- Kind: method
- Signature: (self, soundEnvClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl", 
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

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._clearSoundEnv

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl", 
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

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl._restartSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl", 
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

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl"
}

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl", 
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

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl", 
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

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl.setEnvForSpace

- Kind: method
- Signature: (self, spaceID, newEnv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl", 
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

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl", 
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

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl", 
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

### gui.sounds.sounds_ctrl.GuiAmbientsCtrl.stopAllSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.GuiAmbientsCtrl", 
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

### gui.sounds.sounds_ctrl.IGameSessionController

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

### gui.sounds.sounds_ctrl.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

### gui.sounds.sounds_ctrl.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController", 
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

### gui.sounds.sounds_ctrl.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController", 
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

### gui.sounds.sounds_ctrl.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController", 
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

### gui.sounds.sounds_ctrl.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController", 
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

### gui.sounds.sounds_ctrl.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController", 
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

### gui.sounds.sounds_ctrl.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController", 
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

### gui.sounds.sounds_ctrl.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

### gui.sounds.sounds_ctrl.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

### gui.sounds.sounds_ctrl.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

### gui.sounds.sounds_ctrl.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

### gui.sounds.sounds_ctrl.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

### gui.sounds.sounds_ctrl.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

### gui.sounds.sounds_ctrl.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController", 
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

### gui.sounds.sounds_ctrl.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

### gui.sounds.sounds_ctrl.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

### gui.sounds.sounds_ctrl.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

### gui.sounds.sounds_ctrl.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IGameSessionController"
}

### gui.sounds.sounds_ctrl.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.sounds.sounds_ctrl.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IItemsCache"
}

### gui.sounds.sounds_ctrl.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IItemsCache"
}

### gui.sounds.sounds_ctrl.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.IItemsCache"
}

### gui.sounds.sounds_ctrl.ISoundsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "disable", 
    "enable", 
    "fini", 
    "init", 
    "isEnabled", 
    "setEnvForSpace", 
    "start", 
    "stop", 
    "system"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.sounds.sounds_ctrl.ISoundsController.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.ISoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/sounds.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.ISoundsController.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.ISoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/sounds.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.ISoundsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.ISoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/sounds.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.ISoundsController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.ISoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/sounds.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.ISoundsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.ISoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/sounds.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.ISoundsController.setEnvForSpace

- Kind: method
- Signature: (self, spaceID, newEnv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.ISoundsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "spaceID", 
      "newEnv"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/sounds.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.ISoundsController.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.ISoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/sounds.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.ISoundsController.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.ISoundsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/sounds.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.ISoundsController.system

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.ISoundsController"
}

### gui.sounds.sounds_ctrl.SOUND_DEBUG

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

### gui.sounds.sounds_ctrl.SoundsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_SoundsController__onPremiumChanged", 
    "_SoundsController__setAccountAttrs", 
    "disable", 
    "enable", 
    "fini", 
    "gameSession", 
    "init", 
    "isEnabled", 
    "itemsCache", 
    "setEnvForSpace", 
    "start", 
    "stop", 
    "system"
  ], 
  "bases": [
    "skeletons.gui.sounds.ISoundsController"
  ]
}

### gui.sounds.sounds_ctrl.SoundsController._SoundsController__onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/sounds_ctrl.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.SoundsController._SoundsController__setAccountAttrs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "restartSounds"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/sounds/sounds_ctrl.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.SoundsController.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/sounds_ctrl.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.SoundsController.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/sounds_ctrl.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.SoundsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/sounds_ctrl.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.SoundsController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/sounds_ctrl.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.SoundsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/sounds_ctrl.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.SoundsController.setEnvForSpace

- Kind: method
- Signature: (self, spaceID, newEnv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "spaceID", 
      "newEnv"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/sounds_ctrl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.SoundsController.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/sounds_ctrl.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.SoundsController.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController", 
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
    "filename": "scripts/client/gui/sounds/sounds_ctrl.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.sounds.sounds_ctrl.SoundsController.system

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.sounds.sounds_ctrl.SoundsController"
}

### gui.sounds.sounds_ctrl.getCurrentSoundSystem

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/sound_systems/__init__.py", 
    "first_line": 9, 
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

- gui.sounds.sounds_ctrl.EnabledStatus — DECLARES_METHOD → gui.sounds.sounds_ctrl.EnabledStatus.isEnabled (Runtime class dictionary)
- gui.sounds.sounds_ctrl.EnabledStatus — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onAmbientChanged (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onEnvChangeRequested (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onGUISpaceEntered (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onGUISpaceLeft (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onSpaceChanged (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onViewDisposed (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onViewLoaded (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__onWindowStatusChanged (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__registerGFSoundEnv (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__registerScaleformSoundEnv (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__removeGFSoundEnv (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.sounds_ctrl.GuiAmbientsCtrl._GuiAmbientsCtrl__removeScaleformSoundEnv (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.sounds_ctrl.GuiAmbientsCtrl._buildSoundEnv (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.sounds_ctrl.GuiAmbientsCtrl._clearSoundEnv (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.sounds_ctrl.GuiAmbientsCtrl._restartSounds (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.sounds_ctrl.GuiAmbientsCtrl.fini (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.sounds_ctrl.GuiAmbientsCtrl.init (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.sounds_ctrl.GuiAmbientsCtrl.setEnvForSpace (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.sounds_ctrl.GuiAmbientsCtrl.start (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.sounds_ctrl.GuiAmbientsCtrl.stop (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_METHOD → gui.sounds.sounds_ctrl.GuiAmbientsCtrl.stopAllSounds (Runtime class dictionary)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — DECLARES_PROPERTY → gui.sounds.sounds_ctrl.GuiAmbientsCtrl.app (Runtime property descriptor)
- gui.sounds.sounds_ctrl.GuiAmbientsCtrl — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.sounds_ctrl.IGameSessionController — DECLARES_METHOD → gui.sounds.sounds_ctrl.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IGameSessionController — DECLARES_METHOD → gui.sounds.sounds_ctrl.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IGameSessionController — DECLARES_METHOD → gui.sounds.sounds_ctrl.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IGameSessionController — DECLARES_METHOD → gui.sounds.sounds_ctrl.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IGameSessionController — DECLARES_METHOD → gui.sounds.sounds_ctrl.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IGameSessionController — DECLARES_METHOD → gui.sounds.sounds_ctrl.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IGameSessionController — DECLARES_METHOD → gui.sounds.sounds_ctrl.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.sounds.sounds_ctrl.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.sounds.sounds_ctrl.IGameSessionController.isAdult (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.sounds.sounds_ctrl.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.sounds.sounds_ctrl.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.sounds.sounds_ctrl.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.sounds.sounds_ctrl.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.sounds.sounds_ctrl.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.sounds.sounds_ctrl.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.sounds.sounds_ctrl.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.sounds.sounds_ctrl.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IGameSessionController — DECLARES_PROPERTY → gui.sounds.sounds_ctrl.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.sounds.sounds_ctrl.IItemsCache — DECLARES_METHOD → gui.sounds.sounds_ctrl.IItemsCache.fini (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IItemsCache — DECLARES_METHOD → gui.sounds.sounds_ctrl.IItemsCache.init (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IItemsCache — DECLARES_METHOD → gui.sounds.sounds_ctrl.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IItemsCache — DECLARES_METHOD → gui.sounds.sounds_ctrl.IItemsCache.update (Runtime class dictionary)
- gui.sounds.sounds_ctrl.IItemsCache — DECLARES_PROPERTY → gui.sounds.sounds_ctrl.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IItemsCache — DECLARES_PROPERTY → gui.sounds.sounds_ctrl.IItemsCache.items (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IItemsCache — DECLARES_PROPERTY → gui.sounds.sounds_ctrl.IItemsCache.waitForSync (Runtime property descriptor)
- gui.sounds.sounds_ctrl.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.sounds.sounds_ctrl.ISoundsController — DECLARES_METHOD → gui.sounds.sounds_ctrl.ISoundsController.disable (Runtime class dictionary)
- gui.sounds.sounds_ctrl.ISoundsController — DECLARES_METHOD → gui.sounds.sounds_ctrl.ISoundsController.enable (Runtime class dictionary)
- gui.sounds.sounds_ctrl.ISoundsController — DECLARES_METHOD → gui.sounds.sounds_ctrl.ISoundsController.fini (Runtime class dictionary)
- gui.sounds.sounds_ctrl.ISoundsController — DECLARES_METHOD → gui.sounds.sounds_ctrl.ISoundsController.init (Runtime class dictionary)
- gui.sounds.sounds_ctrl.ISoundsController — DECLARES_METHOD → gui.sounds.sounds_ctrl.ISoundsController.isEnabled (Runtime class dictionary)
- gui.sounds.sounds_ctrl.ISoundsController — DECLARES_METHOD → gui.sounds.sounds_ctrl.ISoundsController.setEnvForSpace (Runtime class dictionary)
- gui.sounds.sounds_ctrl.ISoundsController — DECLARES_METHOD → gui.sounds.sounds_ctrl.ISoundsController.start (Runtime class dictionary)
- gui.sounds.sounds_ctrl.ISoundsController — DECLARES_METHOD → gui.sounds.sounds_ctrl.ISoundsController.stop (Runtime class dictionary)
- gui.sounds.sounds_ctrl.ISoundsController — DECLARES_PROPERTY → gui.sounds.sounds_ctrl.ISoundsController.system (Runtime property descriptor)
- gui.sounds.sounds_ctrl.ISoundsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.sounds.sounds_ctrl.SoundsController — DECLARES_METHOD → gui.sounds.sounds_ctrl.SoundsController._SoundsController__onPremiumChanged (Runtime class dictionary)
- gui.sounds.sounds_ctrl.SoundsController — DECLARES_METHOD → gui.sounds.sounds_ctrl.SoundsController._SoundsController__setAccountAttrs (Runtime class dictionary)
- gui.sounds.sounds_ctrl.SoundsController — DECLARES_METHOD → gui.sounds.sounds_ctrl.SoundsController.disable (Runtime class dictionary)
- gui.sounds.sounds_ctrl.SoundsController — DECLARES_METHOD → gui.sounds.sounds_ctrl.SoundsController.enable (Runtime class dictionary)
- gui.sounds.sounds_ctrl.SoundsController — DECLARES_METHOD → gui.sounds.sounds_ctrl.SoundsController.fini (Runtime class dictionary)
- gui.sounds.sounds_ctrl.SoundsController — DECLARES_METHOD → gui.sounds.sounds_ctrl.SoundsController.init (Runtime class dictionary)
- gui.sounds.sounds_ctrl.SoundsController — DECLARES_METHOD → gui.sounds.sounds_ctrl.SoundsController.isEnabled (Runtime class dictionary)
- gui.sounds.sounds_ctrl.SoundsController — DECLARES_METHOD → gui.sounds.sounds_ctrl.SoundsController.setEnvForSpace (Runtime class dictionary)
- gui.sounds.sounds_ctrl.SoundsController — DECLARES_METHOD → gui.sounds.sounds_ctrl.SoundsController.start (Runtime class dictionary)
- gui.sounds.sounds_ctrl.SoundsController — DECLARES_METHOD → gui.sounds.sounds_ctrl.SoundsController.stop (Runtime class dictionary)
- gui.sounds.sounds_ctrl.SoundsController — DECLARES_PROPERTY → gui.sounds.sounds_ctrl.SoundsController.system (Runtime property descriptor)
- gui.sounds.sounds_ctrl.SoundsController — INHERITS → skeletons.gui.sounds.ISoundsController (Runtime class __bases__)
- gui.sounds.sounds_ctrl — IMPORTS → MusicControllerWWISE (Runtime module namespace reference)
- gui.sounds.sounds_ctrl — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.sounds.sounds_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.sounds.sounds_ctrl — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:12Z | runtime_introspection | Read-only REPL inventory: 77 symbols and 78 relationships.
