# gui.Scaleform.daapi.view.battle.shared.drone_music_player runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.drone_music_player
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:53Z
- Symbols: 180
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.drone_music_player

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "ARENA_GUI_TYPE_LABEL", 
    "ARENA_PERIOD", 
    "BigWorld", 
    "CONST_CONTAINER", 
    "DroneMusicPlayer", 
    "Event", 
    "IAbstractPeriodView", 
    "IArenaLoadController", 
    "IBattleFieldListener", 
    "IBattleSessionProvider", 
    "ISpecialSoundCtrl", 
    "ITeamBasesListener", 
    "IViewComponentsCtrlListener", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "MUSIC_ID_TO_SEVERITY", 
    "SoundGroups", 
    "TYPE_CHECKING", 
    "WWISE", 
    "_AlliedBaseCaptureCondition", 
    "_AlliesHPCondition", 
    "_BaseCaptureCondition", 
    "_Condition", 
    "_DeadAlliesCondition", 
    "_DeadEnemiesCondition", 
    "_DeadVehiclesCondition", 
    "_EnemiesHPCondition", 
    "_EnemyBaseCaptureCondition", 
    "_MusicID", 
    "_RtpcEvents", 
    "_Severity", 
    "_TeamHPCondition", 
    "_TimeRemainedCondition", 
    "_delegate", 
    "_initCondition", 
    "absolute_import", 
    "dependency", 
    "division", 
    "partial", 
    "team_bases_ctrl", 
    "time", 
    "viewitems", 
    "viewvalues", 
    "wraps"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ARENA_GUI_TYPE_LABEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "LABELS"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ARENA_PERIOD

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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_DroneMusicPlayer__checkFullInitialization", 
    "_DroneMusicPlayer__checkInitialization", 
    "_DroneMusicPlayer__isMusicCurrentlyPlaying", 
    "_DroneMusicPlayer__isProperBattlePeroid", 
    "_DroneMusicPlayer__onConditionChangedItself", 
    "_DroneMusicPlayer__playMusic", 
    "_DroneMusicPlayer__specialSounds", 
    "_DroneMusicPlayer__stopMusic", 
    "_SETTING_TO_CONDITION_MAPPING", 
    "_delegateToConditions", 
    "_initializeConditionsData", 
    "_initializeMusicData", 
    "_launchEvent", 
    "_playMusic", 
    "_playingMusicID", 
    "_setPlayingMusicID", 
    "_stopMusic", 
    "_validateConditions", 
    "addCapturingTeamBase", 
    "arenaLoadCompleted", 
    "detachedFromCtrl", 
    "removeTeamBase", 
    "removeTeamsBases", 
    "sessionProvider", 
    "setNoBaseCapturing", 
    "setPeriod", 
    "setTotalTime", 
    "updateDeadVehicles", 
    "updateTeamBasePoints", 
    "updateTeamHealth"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
    "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener", 
    "gui.battle_control.view_components.IViewComponentsCtrlListener", 
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__checkFullInitialization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__checkInitialization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__isMusicCurrentlyPlaying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__isProperBattlePeroid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__onConditionChangedItself

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__playMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__stopMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._delegateToConditions

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._initializeConditionsData

- Kind: method
- Signature: (self, arena_type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arena_type"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._initializeMusicData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._launchEvent

- Kind: method
- Signature: (self, soundType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._playMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._playingMusicID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._setPlayingMusicID

- Kind: method
- Signature: (self, playingMusicID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playingMusicID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._stopMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._validateConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.addCapturingTeamBase

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.detachedFromCtrl

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.removeTeamBase

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.removeTeamsBases

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.setNoBaseCapturing

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.setPeriod

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.setTotalTime

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.updateDeadVehicles

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.updateTeamBasePoints

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.updateTeamHealth

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView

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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.hideCountdown

- Kind: method
- Signature: (self, state, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.hideTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.setAdditionalInfo

- Kind: method
- Signature: (self, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.updateBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "arenaLoadCompleted", 
    "getCtrlScope", 
    "spaceLoadCompleted", 
    "spaceLoadStarted", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController.spaceLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController.spaceLoadStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController.updateSpaceLoadProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener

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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener.updateDeadVehicles

- Kind: method
- Signature: (self, aliveAllies, deadAllies, aliveEnemies, deadEnemies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener.updateTeamHealth

- Kind: method
- Signature: (self, alliesHP, enemiesHP, totalAlliesHP, totalEnemiesHP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener.updateVehicleHealth

- Kind: method
- Signature: (self, vehicleID, newHealth, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl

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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.arenaMusicSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.checkTagForSpecialVoice

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.setPlayerVehicle

- Kind: method
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl", 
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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.specialVoice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addCapturedTeamBase", 
    "addCapturingTeamBase", 
    "blockTeamBaseCapturing", 
    "removeTeamBase", 
    "removeTeamsBases", 
    "setNoBaseCapturing", 
    "setOffsetForEnemyPoints", 
    "setTeamBaseCaptured", 
    "stopTeamBaseCapturing", 
    "updateTeamBasePoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.addCapturedTeamBase

- Kind: method
- Signature: (self, clientID, playerTeam, timeLeft, invadersCnt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "clientID", 
      "playerTeam", 
      "timeLeft", 
      "invadersCnt"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.addCapturingTeamBase

- Kind: method
- Signature: (self, clientID, playerTeam, points, rate, timeLeft, invadersCnt, capturingStopped)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "clientID", 
      "playerTeam", 
      "points", 
      "rate", 
      "timeLeft", 
      "invadersCnt", 
      "capturingStopped"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.blockTeamBaseCapturing

- Kind: method
- Signature: (self, clientID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientID", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.removeTeamBase

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.removeTeamsBases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.setNoBaseCapturing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.setOffsetForEnemyPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.setTeamBaseCaptured

- Kind: method
- Signature: (self, clientID, playerTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientID", 
      "playerTeam"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.stopTeamBaseCapturing

- Kind: method
- Signature: (self, clientID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientID", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.updateTeamBasePoints

- Kind: method
- Signature: (self, clientID, points, rate, timeLeft, invadersCnt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "clientID", 
      "points", 
      "rate", 
      "timeLeft", 
      "invadersCnt"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_bases_ctrl.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IViewComponentsCtrlListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "detachedFromCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.IViewComponentsCtrlListener.detachedFromCtrl

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player.IViewComponentsCtrlListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.LOG_DEBUG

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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.LOG_ERROR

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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getRtpcInvadersCountID", 
    "_getRtpcPointsID", 
    "_getValidBaseMask"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition._getRtpcInvadersCountID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition._getRtpcPointsID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition._getValidBaseMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliesHPCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "updateTeamHealth"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliesHPCondition.updateTeamHealth

- Kind: method
- Signature: (self, alliesHP, enemiesHP, totalAlliesHP, totalEnemiesHP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliesHPCondition", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "alliesHP", 
      "enemiesHP", 
      "totalAlliesHP", 
      "totalEnemiesHP"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_BaseCaptureCondition__setRtpcGlobal", 
    "_getRtpcInvadersCountID", 
    "_getRtpcPointsID", 
    "_getValidBaseMask", 
    "_onCooldownOver", 
    "_pointsToBase", 
    "_validatePoints", 
    "addCapturingTeamBase", 
    "dispose", 
    "removeTeamBase", 
    "removeTeamsBases", 
    "setNoBaseCapturing", 
    "updateTeamBasePoints"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._BaseCaptureCondition__setRtpcGlobal

- Kind: method
- Signature: (self, points, invadersCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "points", 
      "invadersCount"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._getRtpcInvadersCountID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._getRtpcPointsID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._getValidBaseMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._onCooldownOver

- Kind: method
- Signature: (self, startTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._pointsToBase

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._validatePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.addCapturingTeamBase

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.removeTeamBase

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.removeTeamsBases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.setNoBaseCapturing

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.updateTeamBasePoints

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_updateValidValue", 
    "addCapturingTeamBase", 
    "dispose", 
    "getSeverity", 
    "isInitialized", 
    "isSatisfied", 
    "removeTeamBase", 
    "removeTeamsBases", 
    "setTotalTime", 
    "updateDeadVehicles", 
    "updateTeamBasePoints", 
    "updateTeamHealth"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
    "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition._updateValidValue

- Kind: method
- Signature: (self, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.addCapturingTeamBase

- Kind: method
- Signature: (self, clientID, playerTeam, points, rate, timeLeft, invadersCnt, capturingStopped)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "clientID", 
      "playerTeam", 
      "points", 
      "rate", 
      "timeLeft", 
      "invadersCnt", 
      "capturingStopped"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.getSeverity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.isInitialized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.isSatisfied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.removeTeamBase

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.removeTeamsBases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.updateDeadVehicles

- Kind: method
- Signature: (self, aliveAllies, deadAllies, aliveEnemies, deadEnemies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "aliveAllies", 
      "deadAllies", 
      "aliveEnemies", 
      "deadEnemies"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.updateTeamBasePoints

- Kind: method
- Signature: (self, clientID, points, rate, timeLeft, invadersCnt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "clientID", 
      "points", 
      "rate", 
      "timeLeft", 
      "invadersCnt"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.updateTeamHealth

- Kind: method
- Signature: (self, alliesHP, enemiesHP, totalAlliesHP, totalEnemiesHP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "alliesHP", 
      "enemiesHP", 
      "totalAlliesHP", 
      "totalEnemiesHP"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadAlliesCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "updateDeadVehicles"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadAlliesCondition.updateDeadVehicles

- Kind: method
- Signature: (self, aliveAllies, deadAllies, aliveEnemies, deadEnemies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadAlliesCondition", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "aliveAllies", 
      "deadAllies", 
      "aliveEnemies", 
      "deadEnemies"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadEnemiesCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "updateDeadVehicles"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadEnemiesCondition.updateDeadVehicles

- Kind: method
- Signature: (self, aliveAllies, deadAllies, aliveEnemies, deadEnemies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadEnemiesCondition", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "aliveAllies", 
      "deadAllies", 
      "aliveEnemies", 
      "deadEnemies"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_isCriticalAchieved", 
    "updateDeadVehicles"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition._isCriticalAchieved

- Kind: method
- Signature: (self, dead, total)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dead", 
      "total"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition.updateDeadVehicles

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemiesHPCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "updateTeamHealth"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemiesHPCondition.updateTeamHealth

- Kind: method
- Signature: (self, alliesHP, enemiesHP, totalAlliesHP, totalEnemiesHP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemiesHPCondition", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "alliesHP", 
      "enemiesHP", 
      "totalAlliesHP", 
      "totalEnemiesHP"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getRtpcInvadersCountID", 
    "_getRtpcPointsID", 
    "_getValidBaseMask"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition._getRtpcInvadersCountID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition._getRtpcPointsID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition._getValidBaseMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._MusicID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "INTENSIVE", 
    "RELAXED", 
    "STOP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._RtpcEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALLIES_BASE_POINTS_CAPTURING", 
    "ALLIES_INVADERS_COUNT", 
    "ENEMIES_BASE_POINTS_CAPTURING", 
    "ENEMIES_INVADERS_COUNT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._Severity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NONE", 
    "VERY_HIGH"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_isCriticalAchieved", 
    "updateTeamHealth"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition._isCriticalAchieved

- Kind: method
- Signature: (self, currentHP, totalHP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentHP", 
      "totalHP"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition.updateTeamHealth

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_isCriticalAchieved", 
    "_period", 
    "_totalTime", 
    "setPeriod", 
    "setTotalTime"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition._isCriticalAchieved

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition._period

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition._totalTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition"
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition.setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._delegate

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player._initCondition

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/drone_music_player.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.viewitems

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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.viewvalues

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

### gui.Scaleform.daapi.view.battle.shared.drone_music_player.wraps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "wrapped", 
      "assigned", 
      "updated"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/Lib/functools.py", 
    "first_line": 39, 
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

- gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__checkFullInitialization (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__checkInitialization (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__isMusicCurrentlyPlaying (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__isProperBattlePeroid (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__onConditionChangedItself (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__playMusic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._DroneMusicPlayer__stopMusic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._delegateToConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._initializeConditionsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._initializeMusicData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._launchEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._playMusic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._setPlayingMusicID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._stopMusic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._validateConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.addCapturingTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.arenaLoadCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.detachedFromCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.removeTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.removeTeamsBases (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.setNoBaseCapturing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.updateDeadVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.updateTeamBasePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer.updateTeamHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer._playingMusicID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — INHERITS → gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — INHERITS → gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer — INHERITS → gui.battle_control.view_components.IViewComponentsCtrlListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.setState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IAbstractPeriodView — INHERITS → gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController.arenaLoadCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController.getCtrlScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController.spaceLoadCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController.spaceLoadStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController.updateSpaceLoadProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IArenaLoadController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener.updateDeadVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener.updateTeamHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener.updateVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleFieldListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl.specialVoice (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ISpecialSoundCtrl — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.addCapturedTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.addCapturingTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.blockTeamBaseCapturing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.removeTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.removeTeamsBases (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.setNoBaseCapturing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.setOffsetForEnemyPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.setTeamBaseCaptured (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.stopTeamBaseCapturing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener.updateTeamBasePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.ITeamBasesListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IViewComponentsCtrlListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player.IViewComponentsCtrlListener.detachedFromCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.IViewComponentsCtrlListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition._getRtpcInvadersCountID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition._getRtpcPointsID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition._getValidBaseMask (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliedBaseCaptureCondition — INHERITS → gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliesHPCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliesHPCondition.updateTeamHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._AlliesHPCondition — INHERITS → gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._BaseCaptureCondition__setRtpcGlobal (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._getRtpcInvadersCountID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._getRtpcPointsID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._getValidBaseMask (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._onCooldownOver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._validatePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.addCapturingTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.removeTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.removeTeamsBases (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.setNoBaseCapturing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition.updateTeamBasePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition._pointsToBase (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition — INHERITS → gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition._updateValidValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.addCapturingTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.getSeverity (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.isInitialized (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.isSatisfied (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.removeTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.removeTeamsBases (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.updateDeadVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.updateTeamBasePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition.updateTeamHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition — INHERITS → gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition — INHERITS → gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadAlliesCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadAlliesCondition.updateDeadVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadAlliesCondition — INHERITS → gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadEnemiesCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadEnemiesCondition.updateDeadVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadEnemiesCondition — INHERITS → gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition._isCriticalAchieved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition.updateDeadVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._DeadVehiclesCondition — INHERITS → gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemiesHPCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemiesHPCondition.updateTeamHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemiesHPCondition — INHERITS → gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition._getRtpcInvadersCountID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition._getRtpcPointsID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition._getValidBaseMask (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._EnemyBaseCaptureCondition — INHERITS → gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._MusicID — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._RtpcEvents — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._Severity — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition._isCriticalAchieved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition.updateTeamHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._TeamHPCondition — INHERITS → gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition._isCriticalAchieved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition._period (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition._totalTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition — INHERITS → gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player — IMPORTS → Event (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player — IMPORTS → WWISE (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player — IMPORTS → gui.battle_control.controllers.team_bases_ctrl (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.drone_music_player — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:53Z | runtime_introspection | Read-only REPL inventory: 180 symbols and 182 relationships.
