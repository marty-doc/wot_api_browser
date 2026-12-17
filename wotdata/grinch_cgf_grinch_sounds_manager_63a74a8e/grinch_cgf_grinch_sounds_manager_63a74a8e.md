# grinch.cgf.grinch_sounds_manager runtime API

- Module: grinch.cgf.grinch_sounds_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:57Z
- Symbols: 82
- Resources: 0

## Runtime symbols

### grinch.cgf.grinch_sounds_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "CallbacksSetByID", 
    "GameplayEnterSoundSystem", 
    "GiftPickupAndDeliverSoundSystem", 
    "GrinchMusicSystem", 
    "IBattleSessionProvider", 
    "IS_CHINA", 
    "LanguageSwitchSystem", 
    "MusicGiftSpawnEvent", 
    "PresentComponent", 
    "WWISE", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "sound_helpers", 
    "typing"
  ]
}

### grinch.cgf.grinch_sounds_manager.ARENA_PERIOD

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

### grinch.cgf.grinch_sounds_manager.CallbackDelayer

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

### grinch.cgf.grinch_sounds_manager.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbackDelayer", 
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

### grinch.cgf.grinch_sounds_manager.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbackDelayer", 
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

### grinch.cgf.grinch_sounds_manager.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbackDelayer", 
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

### grinch.cgf.grinch_sounds_manager.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbackDelayer", 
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

### grinch.cgf.grinch_sounds_manager.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbackDelayer", 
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

### grinch.cgf.grinch_sounds_manager.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbackDelayer", 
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

### grinch.cgf.grinch_sounds_manager.CallbacksSetByID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbacksSetByID__callbackIDs", 
    "_CallbacksSetByID__funcWrapper", 
    "clear", 
    "delayCallback", 
    "hasDelayedCallbackID", 
    "stopCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.grinch_sounds_manager.CallbacksSetByID._CallbacksSetByID__funcWrapper

- Kind: method
- Signature: (self, uniqueID, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbacksSetByID", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.cgf.grinch_sounds_manager.CallbacksSetByID.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbacksSetByID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.CallbacksSetByID.delayCallback

- Kind: method
- Signature: (self, uniqueID, seconds, function, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbacksSetByID", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "seconds", 
      "function"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.cgf.grinch_sounds_manager.CallbacksSetByID.hasDelayedCallbackID

- Kind: method
- Signature: (self, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbacksSetByID", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.CallbacksSetByID.stopCallback

- Kind: method
- Signature: (self, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbacksSetByID", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Reactions", 
    "_GRINCH_GAMEPLAY_EXIT", 
    "_GRINCH_VO_PREBATTLE", 
    "_GameplayEnterSoundSystem__onArenaPeriodChange", 
    "_GameplayEnterSoundSystem__playExitSound", 
    "_GameplayEnterSoundSystem__playPrebattleVo", 
    "_GameplayEnterSoundSystem__sessionProvider", 
    "_PREBATTLE_VO_START_TIME", 
    "onMappingLoaded", 
    "onMappingUnloaded"
  ], 
  "bases": [
    "CGF.System", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem._GameplayEnterSoundSystem__onArenaPeriodChange

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/grinch_sounds_manager.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem._GameplayEnterSoundSystem__playExitSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/grinch_sounds_manager.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem._GameplayEnterSoundSystem__playPrebattleVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/grinch_sounds_manager.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/grinch_sounds_manager.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/grinch_sounds_manager.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "Activated", 
    "Deactivated", 
    "Reactions", 
    "_GRINCH_GIFT_DELIVERED", 
    "_GRINCH_GIFT_LOST", 
    "_GRINCH_GIFT_PICKUP", 
    "_GRINCH_GIFT_PICKUP_FULL", 
    "_GiftPickupAndDeliverSoundSystem__onVehicleKilled", 
    "_GiftPickupAndDeliverSoundSystem__sessionProvider", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onVehiclePresentsChanged", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem._GiftPickupAndDeliverSoundSystem__onVehicleKilled

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/grinch_sounds_manager.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/grinch_sounds_manager.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/grinch_sounds_manager.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem.onVehiclePresentsChanged

- Kind: method
- Signature: (self, vehicleID, oldPresents, newPresents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "oldPresents", 
      "newPresents"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/grinch_sounds_manager.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/grinch_sounds_manager.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "Reactions", 
    "_COUNT_DOWN_DURATION", 
    "_GIFT_SPAWN_EVENT_TIMES", 
    "_GrinchMusicSystem__getUniqueCallbackID", 
    "_GrinchMusicSystem__onArenaPeriodChange", 
    "_GrinchMusicSystem__removeCallbacks", 
    "_GrinchMusicSystem__resetCallbacks", 
    "_GrinchMusicSystem__sessionProvider", 
    "_GrinchMusicSystem__triggerMusicEvent", 
    "_MUSIC_BATTLE_END", 
    "_MUSIC_BATTLE_START", 
    "_MUSIC_RECONNECTED", 
    "onMappingLoaded", 
    "onMappingUnloaded"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__getUniqueCallbackID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GrinchMusicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/grinch_sounds_manager.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__onArenaPeriodChange

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GrinchMusicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/grinch_sounds_manager.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__removeCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GrinchMusicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/grinch_sounds_manager.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__resetCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GrinchMusicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/grinch_sounds_manager.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__triggerMusicEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GrinchMusicSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "musicEventName", 
      "soundEventName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "grinch/scripts/client/grinch/cgf/grinch_sounds_manager.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GrinchMusicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/grinch_sounds_manager.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GrinchMusicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/grinch_sounds_manager.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider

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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider", 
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

### grinch.cgf.grinch_sounds_manager.IS_CHINA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Reactions", 
    "_NAME", 
    "_VALUE_CN", 
    "_VALUE_NON_RU", 
    "_getValue", 
    "getLanguageSwitch", 
    "getSwitchGroupName", 
    "onMappingLoaded"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem._getValue

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/grinch_sounds_manager.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem.getLanguageSwitch

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/grinch_sounds_manager.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem.getSwitchGroupName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/grinch_sounds_manager.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/grinch_sounds_manager.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.MusicGiftSpawnEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FIRST", 
    "LAST", 
    "SECOND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.grinch_sounds_manager.PresentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "bigPresent", 
    "category", 
    "editorTitle", 
    "getVehicle", 
    "present", 
    "rotationTarget", 
    "setVehicle", 
    "top", 
    "topY", 
    "topYBig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.grinch_sounds_manager.PresentComponent.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.PresentComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/presents.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager.PresentComponent.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.PresentComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/presents.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.grinch_sounds_manager._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.cgf.grinch_sounds_manager.CallbackDelayer — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbackDelayer — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbackDelayer — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.CallbackDelayer.delayCallback (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbackDelayer — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.CallbackDelayer.destroy (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbackDelayer — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbackDelayer — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.CallbackDelayer.stopCallback (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- grinch.cgf.grinch_sounds_manager.CallbacksSetByID — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.CallbacksSetByID._CallbacksSetByID__funcWrapper (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbacksSetByID — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.CallbacksSetByID.clear (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbacksSetByID — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.CallbacksSetByID.delayCallback (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbacksSetByID — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.CallbacksSetByID.hasDelayedCallbackID (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbacksSetByID — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.CallbacksSetByID.stopCallback (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbacksSetByID — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem._GameplayEnterSoundSystem__onArenaPeriodChange (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem._GameplayEnterSoundSystem__playExitSound (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem._GameplayEnterSoundSystem__playPrebattleVo (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem.onMappingLoaded (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem.onMappingUnloaded (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem — INHERITS → CGF.System (Runtime class __bases__)
- grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem._GiftPickupAndDeliverSoundSystem__onVehicleKilled (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem.onMappingLoaded (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem.onMappingUnloaded (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem.onVehiclePresentsChanged (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem.update (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem — INHERITS → CGF.System (Runtime class __bases__)
- grinch.cgf.grinch_sounds_manager.GrinchMusicSystem — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__getUniqueCallbackID (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GrinchMusicSystem — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__onArenaPeriodChange (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GrinchMusicSystem — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__removeCallbacks (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GrinchMusicSystem — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__resetCallbacks (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GrinchMusicSystem — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__triggerMusicEvent (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GrinchMusicSystem — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.GrinchMusicSystem.onMappingLoaded (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GrinchMusicSystem — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.GrinchMusicSystem.onMappingUnloaded (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GrinchMusicSystem — INHERITS → CGF.System (Runtime class __bases__)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem._getValue (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem.getLanguageSwitch (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem.getSwitchGroupName (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem.onMappingLoaded (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem — INHERITS → CGF.System (Runtime class __bases__)
- grinch.cgf.grinch_sounds_manager.MusicGiftSpawnEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.grinch_sounds_manager.PresentComponent — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.PresentComponent.getVehicle (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.PresentComponent — DECLARES_METHOD → grinch.cgf.grinch_sounds_manager.PresentComponent.setVehicle (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.PresentComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.grinch_sounds_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.cgf.grinch_sounds_manager — IMPORTS → BigWorld (Runtime module namespace reference)
- grinch.cgf.grinch_sounds_manager — IMPORTS → CGF (Runtime module namespace reference)
- grinch.cgf.grinch_sounds_manager — IMPORTS → WWISE (Runtime module namespace reference)
- grinch.cgf.grinch_sounds_manager — IMPORTS → grinch.cgf.sound_helpers (Runtime module namespace reference)
- grinch.cgf.grinch_sounds_manager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch.cgf.grinch_sounds_manager — IMPORTS → logging (Runtime module namespace reference)
- grinch.cgf.grinch_sounds_manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:57Z | runtime_introspection | Read-only REPL inventory: 82 symbols and 87 relationships.
