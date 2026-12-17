# battleground.bot_drop_object runtime API

- Module: battleground.bot_drop_object
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:38Z
- Symbols: 84
- Resources: 0

## Runtime symbols

### battleground.bot_drop_object

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AirdropType", 
    "AnimationSequence", 
    "BattleReplay", 
    "BigWorld", 
    "BotAirdrop", 
    "CGF", 
    "CallbackDelayer", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "ISelfAssembler", 
    "Math", 
    "SequenceComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_replayEvents", 
    "logging", 
    "makeCallbackWeak", 
    "partial", 
    "vehicles"
  ]
}

### battleground.bot_drop_object.AirdropType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BOT", 
    "BOT_CLING", 
    "LOOT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.bot_drop_object.BotAirdrop

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ALTITUDE_CORRECTING", 
    "END_ANIMATION_TIME_CORRECTING", 
    "TYPE_TO_EQUIPMENT", 
    "_BotAirdrop__createDeliveryEffect", 
    "_BotAirdrop__createMarkerArea", 
    "_BotAirdrop__deliveryEffect", 
    "_BotAirdrop__deliveryPosition", 
    "_BotAirdrop__deliveryTime", 
    "_BotAirdrop__dynamicObjectsCache", 
    "_BotAirdrop__getEffect", 
    "_BotAirdrop__getEquipmentDescr", 
    "_BotAirdrop__markerArea", 
    "_BotAirdrop__on3dEffectLoaded", 
    "_BotAirdrop__onDeliverEffectLoaded", 
    "_BotAirdrop__onReplayTimeWarpStart", 
    "_BotAirdrop__plannedAnimDuration", 
    "_BotAirdrop__removeDeliveryEffect", 
    "_BotAirdrop__removeMarkerArea", 
    "_BotAirdrop__sessionProvider", 
    "_BotAirdrop__teamID", 
    "_BotAirdrop__yawAxis", 
    "destroy", 
    "owner", 
    "start"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "battleground.iself_assembler.ISelfAssembler"
  ]
}

### battleground.bot_drop_object.BotAirdrop._BotAirdrop__createDeliveryEffect

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.BotAirdrop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/bot_drop_object.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.BotAirdrop._BotAirdrop__createMarkerArea

- Kind: method
- Signature: (self, config, equipmentDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.BotAirdrop", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "config", 
      "equipmentDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/bot_drop_object.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.BotAirdrop._BotAirdrop__getEffect

- Kind: method
- Signature: (self, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.BotAirdrop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effects"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/bot_drop_object.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.BotAirdrop._BotAirdrop__getEquipmentDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.BotAirdrop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/bot_drop_object.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.BotAirdrop._BotAirdrop__on3dEffectLoaded

- Kind: method
- Signature: (self, equipmentDescr, effectP, position, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.BotAirdrop", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "equipmentDescr", 
      "effectP", 
      "position", 
      "resourceRefs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/bot_drop_object.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.BotAirdrop._BotAirdrop__onDeliverEffectLoaded

- Kind: method
- Signature: (self, effectP, position, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.BotAirdrop", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "effectP", 
      "position", 
      "resourceRefs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/bot_drop_object.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.BotAirdrop._BotAirdrop__onReplayTimeWarpStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.BotAirdrop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/bot_drop_object.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.BotAirdrop._BotAirdrop__removeDeliveryEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.BotAirdrop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/bot_drop_object.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.BotAirdrop._BotAirdrop__removeMarkerArea

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.BotAirdrop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/bot_drop_object.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.BotAirdrop.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.BotAirdrop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/bot_drop_object.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.BotAirdrop.start

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.BotAirdrop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/battleground/bot_drop_object.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battleground.bot_drop_object.CallbackDelayer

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

### battleground.bot_drop_object.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.CallbackDelayer", 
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

### battleground.bot_drop_object.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.CallbackDelayer", 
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

### battleground.bot_drop_object.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.CallbackDelayer", 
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

### battleground.bot_drop_object.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.CallbackDelayer", 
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

### battleground.bot_drop_object.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.CallbackDelayer", 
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

### battleground.bot_drop_object.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.CallbackDelayer", 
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

### battleground.bot_drop_object.IBattleDynamicObjectsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.bot_drop_object.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 3, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feature"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.IBattleSessionProvider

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

### battleground.bot_drop_object.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

### battleground.bot_drop_object.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

### battleground.bot_drop_object.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

### battleground.bot_drop_object.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

### battleground.bot_drop_object.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

### battleground.bot_drop_object.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

### battleground.bot_drop_object.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider", 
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

### battleground.bot_drop_object.ISelfAssembler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "assembleOnLoad"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.bot_drop_object.ISelfAssembler.assembleOnLoad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.ISelfAssembler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/battleground/iself_assembler.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.SequenceComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_SequenceComponent__startUnchecked", 
    "_SequenceComponent__stopUnchecked", 
    "bindAsTerrainEffect", 
    "bindToCompound", 
    "bindToModel", 
    "createTerrainEffect", 
    "deactivate", 
    "destroy", 
    "disable", 
    "enable", 
    "sequenceAnimator", 
    "setTrigger", 
    "start", 
    "stop", 
    "unbind"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

### battleground.bot_drop_object.SequenceComponent._SequenceComponent__startUnchecked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.SequenceComponent._SequenceComponent__stopUnchecked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.SequenceComponent.bindAsTerrainEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "spaceId", 
      "scale", 
      "loopCount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.SequenceComponent.bindToCompound

- Kind: method
- Signature: (self, compound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compound"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.SequenceComponent.bindToModel

- Kind: method
- Signature: (self, model, spaceId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "spaceId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.SequenceComponent.createTerrainEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "scale", 
      "loopCount", 
      "rotation"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.SequenceComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.SequenceComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.SequenceComponent.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.SequenceComponent.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.SequenceComponent.sequenceAnimator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.bot_drop_object.SequenceComponent"
}

### battleground.bot_drop_object.SequenceComponent.setTrigger

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.SequenceComponent.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.SequenceComponent.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object.SequenceComponent.unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.bot_drop_object.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.bot_drop_object._logger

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

### battleground.bot_drop_object.g_replayEvents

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

### battleground.bot_drop_object.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callback"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/stricted_loading.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battleground.bot_drop_object.partial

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battleground.bot_drop_object.AirdropType — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.bot_drop_object.BotAirdrop — DECLARES_METHOD → battleground.bot_drop_object.BotAirdrop._BotAirdrop__createDeliveryEffect (Runtime class dictionary)
- battleground.bot_drop_object.BotAirdrop — DECLARES_METHOD → battleground.bot_drop_object.BotAirdrop._BotAirdrop__createMarkerArea (Runtime class dictionary)
- battleground.bot_drop_object.BotAirdrop — DECLARES_METHOD → battleground.bot_drop_object.BotAirdrop._BotAirdrop__getEffect (Runtime class dictionary)
- battleground.bot_drop_object.BotAirdrop — DECLARES_METHOD → battleground.bot_drop_object.BotAirdrop._BotAirdrop__getEquipmentDescr (Runtime class dictionary)
- battleground.bot_drop_object.BotAirdrop — DECLARES_METHOD → battleground.bot_drop_object.BotAirdrop._BotAirdrop__on3dEffectLoaded (Runtime class dictionary)
- battleground.bot_drop_object.BotAirdrop — DECLARES_METHOD → battleground.bot_drop_object.BotAirdrop._BotAirdrop__onDeliverEffectLoaded (Runtime class dictionary)
- battleground.bot_drop_object.BotAirdrop — DECLARES_METHOD → battleground.bot_drop_object.BotAirdrop._BotAirdrop__onReplayTimeWarpStart (Runtime class dictionary)
- battleground.bot_drop_object.BotAirdrop — DECLARES_METHOD → battleground.bot_drop_object.BotAirdrop._BotAirdrop__removeDeliveryEffect (Runtime class dictionary)
- battleground.bot_drop_object.BotAirdrop — DECLARES_METHOD → battleground.bot_drop_object.BotAirdrop._BotAirdrop__removeMarkerArea (Runtime class dictionary)
- battleground.bot_drop_object.BotAirdrop — DECLARES_METHOD → battleground.bot_drop_object.BotAirdrop.destroy (Runtime class dictionary)
- battleground.bot_drop_object.BotAirdrop — DECLARES_METHOD → battleground.bot_drop_object.BotAirdrop.start (Runtime class dictionary)
- battleground.bot_drop_object.BotAirdrop — INHERITS → battleground.iself_assembler.ISelfAssembler (Runtime class __bases__)
- battleground.bot_drop_object.BotAirdrop — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.bot_drop_object.CallbackDelayer — DECLARES_METHOD → battleground.bot_drop_object.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- battleground.bot_drop_object.CallbackDelayer — DECLARES_METHOD → battleground.bot_drop_object.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- battleground.bot_drop_object.CallbackDelayer — DECLARES_METHOD → battleground.bot_drop_object.CallbackDelayer.delayCallback (Runtime class dictionary)
- battleground.bot_drop_object.CallbackDelayer — DECLARES_METHOD → battleground.bot_drop_object.CallbackDelayer.destroy (Runtime class dictionary)
- battleground.bot_drop_object.CallbackDelayer — DECLARES_METHOD → battleground.bot_drop_object.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- battleground.bot_drop_object.CallbackDelayer — DECLARES_METHOD → battleground.bot_drop_object.CallbackDelayer.stopCallback (Runtime class dictionary)
- battleground.bot_drop_object.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- battleground.bot_drop_object.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.bot_drop_object.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- battleground.bot_drop_object.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.bot_drop_object.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- battleground.bot_drop_object.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.bot_drop_object.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- battleground.bot_drop_object.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.bot_drop_object.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- battleground.bot_drop_object.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.exit (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.start (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.stop (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_METHOD → battleground.bot_drop_object.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.bot_drop_object.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.bot_drop_object.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.bot_drop_object.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.bot_drop_object.IBattleSessionProvider.invitations (Runtime property descriptor)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.bot_drop_object.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battleground.bot_drop_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.bot_drop_object.IBattleSessionProvider.shared (Runtime property descriptor)
- battleground.bot_drop_object.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.bot_drop_object.ISelfAssembler — DECLARES_METHOD → battleground.bot_drop_object.ISelfAssembler.assembleOnLoad (Runtime class dictionary)
- battleground.bot_drop_object.ISelfAssembler — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.bot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.bot_drop_object.SequenceComponent._SequenceComponent__startUnchecked (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.bot_drop_object.SequenceComponent._SequenceComponent__stopUnchecked (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.bot_drop_object.SequenceComponent.bindAsTerrainEffect (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.bot_drop_object.SequenceComponent.bindToCompound (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.bot_drop_object.SequenceComponent.bindToModel (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.bot_drop_object.SequenceComponent.createTerrainEffect (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.bot_drop_object.SequenceComponent.deactivate (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.bot_drop_object.SequenceComponent.destroy (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.bot_drop_object.SequenceComponent.disable (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.bot_drop_object.SequenceComponent.enable (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.bot_drop_object.SequenceComponent.setTrigger (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.bot_drop_object.SequenceComponent.start (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.bot_drop_object.SequenceComponent.stop (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent — DECLARES_METHOD → battleground.bot_drop_object.SequenceComponent.unbind (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent — DECLARES_PROPERTY → battleground.bot_drop_object.SequenceComponent.sequenceAnimator (Runtime property descriptor)
- battleground.bot_drop_object.SequenceComponent — INHERITS → components_base.component.Component (Runtime class __bases__)
- battleground.bot_drop_object.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.bot_drop_object — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battleground.bot_drop_object — EXPOSES_RUNTIME_INSTANCE → ReplayEvents._ReplayEvents (Instance found in module global namespace)
- battleground.bot_drop_object — IMPORTS → AnimationSequence (Runtime module namespace reference)
- battleground.bot_drop_object — IMPORTS → BattleReplay (Runtime module namespace reference)
- battleground.bot_drop_object — IMPORTS → BigWorld (Runtime module namespace reference)
- battleground.bot_drop_object — IMPORTS → CGF (Runtime module namespace reference)
- battleground.bot_drop_object — IMPORTS → Math (Runtime module namespace reference)
- battleground.bot_drop_object — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battleground.bot_drop_object — IMPORTS → items.vehicles (Runtime module namespace reference)
- battleground.bot_drop_object — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:38Z | runtime_introspection | Read-only REPL inventory: 84 symbols and 91 relationships.
