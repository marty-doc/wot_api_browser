# comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds runtime API

- Module: comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:28Z
- Symbols: 172
- Resources: 0

## Runtime symbols

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "BAN_PROGRESSION_SOUND_SPACE", 
    "BAN_VIEW_SOUND_SPACE", 
    "BigWorld", 
    "CONST_CONTAINER", 
    "CallbackDelayer", 
    "CommonSoundSpaceSettings", 
    "Comp7BattleSoundController", 
    "ENEMY_VEHICLE_ID", 
    "EQUIPMENT_STAGES", 
    "Enum", 
    "IBattleSessionProvider", 
    "IlluminationFlareTargetController", 
    "PoiBlockReasons", 
    "PoiStatus", 
    "SOUNDS", 
    "SoundGroups", 
    "SoundPlayer", 
    "SoundPlayersBattleController", 
    "StunInfo", 
    "TankSoundObjectsIndexes", 
    "VEHICLE_VIEW_STATE", 
    "VehicleStateSoundPlayer", 
    "WWISE", 
    "_ArtilleryAreaParams", 
    "_ArtillerySoundPlayer", 
    "_BuffSNSoundPlayer", 
    "_EQUIPMENT_ACTIVATED_SOUNDS", 
    "_EQUIPMENT_ARTILLERY_NAMES", 
    "_EQUIPMENT_DEACTIVATED_SOUNDS", 
    "_EQUIPMENT_PREPARING_CANCEL_SOUNDS", 
    "_EQUIPMENT_PREPARING_START_SOUNDS", 
    "_EQUIPMENT_PRE_DEACTIVATION_SOUNDS", 
    "_EquipmentStateSoundPlayer", 
    "_EquipmentZoneSoundPlayer", 
    "_PoiSNSoundPlayer", 
    "_PoiVehicleState", 
    "_PreDeactivationParams", 
    "_PrebattleSoundPlayer", 
    "_RoleSkillSoundPlayer", 
    "_getPlayerVehicle", 
    "_logger", 
    "_play2d", 
    "_playVehiclePC", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "logging", 
    "namedtuple", 
    "nextTick", 
    "partial", 
    "reprSlots", 
    "typing"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.BAN_PROGRESSION_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.BAN_VIEW_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER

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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CommonSoundSpaceSettings(name, entranceStates, exitStates, persistentSounds, stoppableSounds, priorities, autoStart, enterEvent, exitEvent, parentSpace)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autoStart", 
    "enterEvent", 
    "entranceStates", 
    "exitEvent", 
    "exitStates", 
    "name", 
    "parentSpace", 
    "persistentSounds", 
    "priorities", 
    "stoppableSounds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CommonSoundSpaceSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.autoStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.enterEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.entranceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.exitEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.exitStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.parentSpace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.persistentSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.priorities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.stoppableSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initializeSoundPlayers", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController._initializeSoundPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.ENEMY_VEHICLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.EQUIPMENT_STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.EQUIPMENT_STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.EQUIPMENT_STAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider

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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider", 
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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_IlluminationFlareTargetController__onMarkersManagerMarkersCreated", 
    "_IlluminationFlareTargetController__onVehicleControlling", 
    "_IlluminationFlareTargetController__update", 
    "onDestroy", 
    "session", 
    "set_spottedMarker"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController._IlluminationFlareTargetController__onMarkersManagerMarkersCreated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/IlluminationFlareTargetController.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController._IlluminationFlareTargetController__onVehicleControlling

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/IlluminationFlareTargetController.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController._IlluminationFlareTargetController__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/IlluminationFlareTargetController.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/IlluminationFlareTargetController.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController.set_spottedMarker

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/IlluminationFlareTargetController.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.PoiBlockReasons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DAMAGE", 
    "EQUIPMENT", 
    "OVERTURNED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.PoiStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVE", 
    "CAPTURING", 
    "COOLDOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SOUNDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "GENERAL_STATE", 
    "GENERAL_STATE_OFF", 
    "GENERAL_STATE_ON", 
    "PROGRESSBAR_START", 
    "PROGRESSBAR_STOP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_playSound2D", 
    "_subscribe", 
    "_unsubscribe", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer._playSound2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "event", 
      "checkAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SoundPlayersBattleController__destroyPlayers", 
    "_initializeSoundPlayers", 
    "_startPlayers", 
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController._SoundPlayersBattleController__destroyPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController._initializeSoundPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController._startPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

StunInfo(startTime, endTime, duration, totalTime)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "duration", 
    "endTime", 
    "startTime", 
    "totalTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new StunInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new StunInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo.endTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo.startTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo.totalTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.TankSoundObjectsIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CHASSIS", 
    "COUNT", 
    "ENGINE", 
    "GUN", 
    "HIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_onSwitchViewPoint", 
    "_onVehicleStateUpdated", 
    "_sessionProvider", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer._onSwitchViewPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtilleryAreaParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "endTime", 
    "position", 
    "radius", 
    "threatsCurrentVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ArtillerySoundPlayer__ARTILLERY_DAMAGE_PC", 
    "_ArtillerySoundPlayer__ARTILLERY_ENTER", 
    "_ArtillerySoundPlayer__ARTILLERY_EXIT", 
    "_ArtillerySoundPlayer__onEquipmentAreaCreated", 
    "_ArtillerySoundPlayer__sessionProvider", 
    "_ArtillerySoundPlayer__updateAttack", 
    "_subscribe", 
    "_unsubscribe", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer._ArtillerySoundPlayer__onEquipmentAreaCreated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "equipment", 
      "position", 
      "endTime", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer._ArtillerySoundPlayer__updateAttack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._BuffSNSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BuffSNSoundPlayer__EQUIPMENT_STATE_ACTIVATED", 
    "_BuffSNSoundPlayer__RESET_ABILITY", 
    "_onVehicleStateUpdated"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._BuffSNSoundPlayer._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._BuffSNSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_EquipmentStateSoundPlayer__POI_EQUIPMENT_ACTIVATED", 
    "_EquipmentStateSoundPlayer__clearActiveEquipment", 
    "_EquipmentStateSoundPlayer__onEquipmentUpdated", 
    "_EquipmentStateSoundPlayer__onPoiEquipmentUsed", 
    "_EquipmentStateSoundPlayer__play2dFromMapping", 
    "_EquipmentStateSoundPlayer__play2dFromMappingDelayed", 
    "_EquipmentStateSoundPlayer__sessionProvider", 
    "_onSwitchViewPoint", 
    "_onVehicleStateUpdated", 
    "_subscribe", 
    "_unsubscribe", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._EquipmentStateSoundPlayer__clearActiveEquipment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._EquipmentStateSoundPlayer__onEquipmentUpdated

- Kind: method
- Signature: (self, _, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._EquipmentStateSoundPlayer__onPoiEquipmentUsed

- Kind: method
- Signature: (self, equipment, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "equipment", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._EquipmentStateSoundPlayer__play2dFromMapping

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "soundsMapping", 
      "item", 
      "itemName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._EquipmentStateSoundPlayer__play2dFromMappingDelayed

- Kind: method
- Signature: (self, soundsMapping, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "soundsMapping", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._onSwitchViewPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_EquipmentZoneSoundPlayer__EQUIPMENT_ZONE_ENTER", 
    "_EquipmentZoneSoundPlayer__EQUIPMENT_ZONE_EXIT", 
    "_EquipmentZoneSoundPlayer__EQUIPMENT_ZONE_STATE", 
    "_EquipmentZoneSoundPlayer__checkSource", 
    "_EquipmentZoneSoundPlayer__clearActiveEquipment", 
    "_EquipmentZoneSoundPlayer__sessionProvider", 
    "_EquipmentZoneSoundPlayer__setZoneState", 
    "_EquipmentZoneSoundPlayer__stateIsActive", 
    "_onSwitchViewPoint", 
    "_onVehicleStateUpdated", 
    "destroy"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._EquipmentZoneSoundPlayer__checkSource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._EquipmentZoneSoundPlayer__clearActiveEquipment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._EquipmentZoneSoundPlayer__setZoneState

- Kind: method
- Signature: (self, state, enter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "enter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._EquipmentZoneSoundPlayer__stateIsActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._onSwitchViewPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PoiSNSoundPlayer__POI_CAPTURE_BLOCKED", 
    "_PoiSNSoundPlayer__POI_CAPTURE_TIMER_SHOWN", 
    "_PoiSNSoundPlayer__isBlocked", 
    "_PoiSNSoundPlayer__isCapturing", 
    "_PoiSNSoundPlayer__setState", 
    "_onVehicleStateUpdated"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer._PoiSNSoundPlayer__isBlocked

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer._PoiSNSoundPlayer__isCapturing

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer._PoiSNSoundPlayer__setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiVehicleState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BLOCKED", 
    "CAPTURING", 
    "DEFAULT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_PreDeactivationParams(soundName, timeDelta)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "soundName", 
    "timeDelta"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _PreDeactivationParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _PreDeactivationParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams.soundName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams.timeDelta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PrebattleSoundPlayer__CONFIRM_VEHICLE_SELECTION", 
    "_PrebattleSoundPlayer__onSelectionConfirmed", 
    "_PrebattleSoundPlayer__sessionProvider", 
    "_onBattleStarted", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer._PrebattleSoundPlayer__onSelectionConfirmed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer._onBattleStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_RoleSkillSoundPlayer__EQUIPMENT_LEVEL_UP", 
    "_RoleSkillSoundPlayer__onRoleEquipmentStateChanged", 
    "_RoleSkillSoundPlayer__sessionProvider", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
  ]
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer._RoleSkillSoundPlayer__onRoleEquipmentStateChanged

- Kind: method
- Signature: (self, state, previousState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "previousState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._getPlayerVehicle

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
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._play2d

- Kind: function
- Signature: (soundName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "soundName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._playVehiclePC

- Kind: function
- Signature: (soundName, soundObjectIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "soundName", 
      "soundObjectIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/sound_ctrls/comp7_battle_sounds.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.nextTick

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
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.partial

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

### comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.reprSlots

- Kind: function
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/helpers_common.py", 
    "first_line": 441, 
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

- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER.ALL (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER.getIterator (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER.hasKey (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER.hasValue (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer.delayCallback (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer.destroy (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer.stopCallback (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings._make (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.name (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.CommonSoundSpaceSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController._initializeSoundPlayers (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController.startControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController.stopControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Comp7BattleSoundController — INHERITS → gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.EQUIPMENT_STAGES — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Enum — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Enum._convert (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.exit (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.getCtx (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.start (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.stop (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.battleCache (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.dynamic (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.invitations (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider.shared (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController._IlluminationFlareTargetController__onMarkersManagerMarkersCreated (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController._IlluminationFlareTargetController__onVehicleControlling (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController._IlluminationFlareTargetController__update (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController.onDestroy (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController.set_spottedMarker (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.IlluminationFlareTargetController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.PoiBlockReasons — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.PoiStatus — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SOUNDS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController._SoundPlayersBattleController__destroyPlayers (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController._initializeSoundPlayers (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController._startPlayers (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController.getControllerID (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController.startControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController.stopControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayersBattleController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer._playSound2D (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer._subscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer._unsubscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer.destroy (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer.init (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.SoundPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo._asdict (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo._make (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo._replace (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo.duration (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo.endTime (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo.startTime (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo.totalTime (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.StunInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.TankSoundObjectsIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer._subscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer._unsubscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.VehicleStateSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtilleryAreaParams — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer._ArtillerySoundPlayer__onEquipmentAreaCreated (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer._ArtillerySoundPlayer__updateAttack (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer._subscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer._unsubscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer.destroy (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer.init (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._ArtillerySoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._BuffSNSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._BuffSNSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._BuffSNSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._EquipmentStateSoundPlayer__clearActiveEquipment (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._EquipmentStateSoundPlayer__onEquipmentUpdated (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._EquipmentStateSoundPlayer__onPoiEquipmentUsed (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._EquipmentStateSoundPlayer__play2dFromMapping (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._EquipmentStateSoundPlayer__play2dFromMappingDelayed (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._subscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer._unsubscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer.destroy (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer.init (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentStateSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._EquipmentZoneSoundPlayer__checkSource (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._EquipmentZoneSoundPlayer__clearActiveEquipment (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._EquipmentZoneSoundPlayer__setZoneState (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._EquipmentZoneSoundPlayer__stateIsActive (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer.destroy (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._EquipmentZoneSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer._PoiSNSoundPlayer__isBlocked (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer._PoiSNSoundPlayer__isCapturing (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer._PoiSNSoundPlayer__setState (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiSNSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PoiVehicleState — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams._asdict (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams._make (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams._replace (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams.soundName (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams.timeDelta (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PreDeactivationParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer._PrebattleSoundPlayer__onSelectionConfirmed (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer._onBattleStarted (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer._subscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer._unsubscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._PrebattleSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer._RoleSkillSoundPlayer__onRoleEquipmentStateChanged (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer._subscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer._unsubscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds._RoleSkillSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds — IMPORTS → BigWorld (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds — IMPORTS → SoundGroups (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds — IMPORTS → WWISE (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds — IMPORTS → logging (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.sound_ctrls.comp7_battle_sounds — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:28Z | runtime_introspection | Read-only REPL inventory: 172 symbols and 170 relationships.
