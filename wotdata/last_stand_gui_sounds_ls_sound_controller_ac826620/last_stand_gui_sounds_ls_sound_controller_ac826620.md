# last_stand.gui.sounds.ls_sound_controller runtime API

- Module: last_stand.gui.sounds.ls_sound_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:56Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### last_stand.gui.sounds.ls_sound_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BattleReplay", 
    "IGlobalListener", 
    "IGuiLoader", 
    "ILSController", 
    "ILSSoundController", 
    "IS_CHINA", 
    "LSSoundController", 
    "LS_ENTER_EVENT", 
    "LS_EXIT_EVENT", 
    "SoundGroups", 
    "SoundLanguage", 
    "WWISE", 
    "_SOUNDS_WINDOW_STATUS_UPDATE", 
    "_StatusUpdateEvent", 
    "_StatusUpdateOperation", 
    "_StatusUpdateState", 
    "absolute_import", 
    "dependency", 
    "getClientLanguage", 
    "playSound"
  ]
}

### last_stand.gui.sounds.ls_sound_controller.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### last_stand.gui.sounds.ls_sound_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.IGuiLoader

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

### last_stand.gui.sounds.ls_sound_controller.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.IGuiLoader"
}

### last_stand.gui.sounds.ls_sound_controller.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.IGuiLoader", 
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

### last_stand.gui.sounds.ls_sound_controller.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.IGuiLoader"
}

### last_stand.gui.sounds.ls_sound_controller.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.IGuiLoader", 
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

### last_stand.gui.sounds.ls_sound_controller.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.IGuiLoader"
}

### last_stand.gui.sounds.ls_sound_controller.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.IGuiLoader"
}

### last_stand.gui.sounds.ls_sound_controller.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.IGuiLoader"
}

### last_stand.gui.sounds.ls_sound_controller.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.IGuiLoader"
}

### last_stand.gui.sounds.ls_sound_controller.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.IGuiLoader"
}

### last_stand.gui.sounds.ls_sound_controller.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.IGuiLoader"
}

### last_stand.gui.sounds.ls_sound_controller.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.IGuiLoader"
}

### last_stand.gui.sounds.ls_sound_controller.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.sounds.ls_sound_controller.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSController"
}

### last_stand.gui.sounds.ls_sound_controller.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.sounds.ls_sound_controller.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.ILSSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "playSoundEvent"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.sounds.ls_sound_controller.ILSSoundController.playSoundEvent

- Kind: method
- Signature: (self, audioEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.ILSSoundController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "audioEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_sound_controller.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.IS_CHINA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### last_stand.gui.sounds.ls_sound_controller.LSSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_LSSoundController__onWindowStatusChanged", 
    "_LSSoundController__setEventVoiceoverLanguage", 
    "_guiLoader", 
    "_playEnter", 
    "_playExit", 
    "lsCtrl", 
    "onAccountBecomeNonPlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onPrbEntitySwitched", 
    "playSoundEvent"
  ], 
  "bases": [
    "last_stand.skeletons.ls_sound_controller.ILSSoundController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### last_stand.gui.sounds.ls_sound_controller.LSSoundController._LSSoundController__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.LSSoundController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/ls_sound_controller.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.LSSoundController._LSSoundController__setEventVoiceoverLanguage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.LSSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/ls_sound_controller.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.LSSoundController._playEnter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.LSSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/ls_sound_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.LSSoundController._playExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.LSSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/ls_sound_controller.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.LSSoundController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.LSSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/ls_sound_controller.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.LSSoundController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.LSSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/ls_sound_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.LSSoundController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.LSSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/ls_sound_controller.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.LSSoundController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.LSSoundController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/ls_sound_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.LSSoundController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.LSSoundController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/ls_sound_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.LSSoundController.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.LSSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/ls_sound_controller.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.LSSoundController.playSoundEvent

- Kind: method
- Signature: (self, audioEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller.LSSoundController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "audioEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/ls_sound_controller.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.LS_ENTER_EVENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.ls_sound_controller.LS_EXIT_EVENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.ls_sound_controller.SoundLanguage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "LANGUAGE_RU", 
    "LANGUAGE_UA", 
    "RU_VOICEOVER_REALM_CODES", 
    "VOICEOVER_CN", 
    "VOICEOVER_EN", 
    "VOICEOVER_LOCALIZATION_SWITCH", 
    "VOICEOVER_RU", 
    "VOICEOVER_UA"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.ls_sound_controller._StatusUpdateEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "execute"
  ], 
  "bases": [
    "last_stand.gui.sounds.ls_sound_controller._StatusUpdateOperation"
  ]
}

### last_stand.gui.sounds.ls_sound_controller._StatusUpdateEvent.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller._StatusUpdateEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/ls_sound_controller.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller._StatusUpdateOperation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "execute"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.sounds.ls_sound_controller._StatusUpdateOperation.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller._StatusUpdateOperation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/ls_sound_controller.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller._StatusUpdateState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "execute"
  ], 
  "bases": [
    "last_stand.gui.sounds.ls_sound_controller._StatusUpdateOperation"
  ]
}

### last_stand.gui.sounds.ls_sound_controller._StatusUpdateState.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ls_sound_controller._StatusUpdateState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/ls_sound_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.getClientLanguage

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
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.ls_sound_controller.playSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/__init__.py", 
    "first_line": 10, 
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

- last_stand.gui.sounds.ls_sound_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.sounds.ls_sound_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.sounds.ls_sound_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.sounds.ls_sound_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.sounds.ls_sound_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.sounds.ls_sound_controller.IGuiLoader — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.IGuiLoader.fini (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.IGuiLoader — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.IGuiLoader.init (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.sounds.ls_sound_controller.IGuiLoader.entitiesFactory (Runtime property descriptor)
- last_stand.gui.sounds.ls_sound_controller.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.sounds.ls_sound_controller.IGuiLoader.formatters (Runtime property descriptor)
- last_stand.gui.sounds.ls_sound_controller.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.sounds.ls_sound_controller.IGuiLoader.layoutManager (Runtime property descriptor)
- last_stand.gui.sounds.ls_sound_controller.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.sounds.ls_sound_controller.IGuiLoader.resourceManager (Runtime property descriptor)
- last_stand.gui.sounds.ls_sound_controller.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.sounds.ls_sound_controller.IGuiLoader.scale (Runtime property descriptor)
- last_stand.gui.sounds.ls_sound_controller.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.sounds.ls_sound_controller.IGuiLoader.systemLocale (Runtime property descriptor)
- last_stand.gui.sounds.ls_sound_controller.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.sounds.ls_sound_controller.IGuiLoader.tutorial (Runtime property descriptor)
- last_stand.gui.sounds.ls_sound_controller.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.sounds.ls_sound_controller.IGuiLoader.uiLogger (Runtime property descriptor)
- last_stand.gui.sounds.ls_sound_controller.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.sounds.ls_sound_controller.IGuiLoader.windowsManager (Runtime property descriptor)
- last_stand.gui.sounds.ls_sound_controller.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.ls_sound_controller.ILSController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.ILSController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.ILSController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.ILSController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.ILSController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.ILSController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.ILSController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.ILSController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.ILSController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.ILSController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.ILSController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.ILSController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.ILSController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.ILSController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.ILSController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.ILSController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.ILSController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.ILSController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.ILSController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.ILSController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.ILSController — DECLARES_PROPERTY → last_stand.gui.sounds.ls_sound_controller.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.sounds.ls_sound_controller.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.sounds.ls_sound_controller.ILSSoundController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.ILSSoundController.playSoundEvent (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.ILSSoundController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.sounds.ls_sound_controller.LSSoundController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.LSSoundController._LSSoundController__onWindowStatusChanged (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.LSSoundController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.LSSoundController._LSSoundController__setEventVoiceoverLanguage (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.LSSoundController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.LSSoundController._playEnter (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.LSSoundController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.LSSoundController._playExit (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.LSSoundController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.LSSoundController.onAccountBecomeNonPlayer (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.LSSoundController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.LSSoundController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.LSSoundController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.LSSoundController.onConnected (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.LSSoundController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.LSSoundController.onLobbyInited (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.LSSoundController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.LSSoundController.onLobbyStarted (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.LSSoundController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.LSSoundController.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.LSSoundController — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller.LSSoundController.playSoundEvent (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller.LSSoundController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.sounds.ls_sound_controller.LSSoundController — INHERITS → last_stand.skeletons.ls_sound_controller.ILSSoundController (Runtime class __bases__)
- last_stand.gui.sounds.ls_sound_controller.SoundLanguage — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.ls_sound_controller._StatusUpdateEvent — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller._StatusUpdateEvent.execute (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller._StatusUpdateEvent — INHERITS → last_stand.gui.sounds.ls_sound_controller._StatusUpdateOperation (Runtime class __bases__)
- last_stand.gui.sounds.ls_sound_controller._StatusUpdateOperation — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller._StatusUpdateOperation.execute (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller._StatusUpdateOperation — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.ls_sound_controller._StatusUpdateState — DECLARES_METHOD → last_stand.gui.sounds.ls_sound_controller._StatusUpdateState.execute (Runtime class dictionary)
- last_stand.gui.sounds.ls_sound_controller._StatusUpdateState — INHERITS → last_stand.gui.sounds.ls_sound_controller._StatusUpdateOperation (Runtime class __bases__)
- last_stand.gui.sounds.ls_sound_controller — IMPORTS → BattleReplay (Runtime module namespace reference)
- last_stand.gui.sounds.ls_sound_controller — IMPORTS → SoundGroups (Runtime module namespace reference)
- last_stand.gui.sounds.ls_sound_controller — IMPORTS → WWISE (Runtime module namespace reference)
- last_stand.gui.sounds.ls_sound_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:56Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 69 relationships.
