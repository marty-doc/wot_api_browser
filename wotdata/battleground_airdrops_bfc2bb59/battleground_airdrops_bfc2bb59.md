# battleground.airdrops runtime API

- Module: battleground.airdrops
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:35Z
- Symbols: 68
- Resources: 0

## Runtime symbols

### battleground.airdrops

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AirdropType", 
    "Airdrops", 
    "AirdropsComponent", 
    "BotAirdrop", 
    "ClientArenaComponent", 
    "IBattleSessionProvider", 
    "PlaneLootAirdrop", 
    "absolute_import", 
    "dependency"
  ]
}

### battleground.airdrops.AirdropType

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

### battleground.airdrops.Airdrops

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Airdrops__sessionProvider", 
    "scheduleBot", 
    "scheduleLoot"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.airdrops.Airdrops.scheduleBot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.Airdrops", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "dropID", 
      "position", 
      "teamID", 
      "yawAxis", 
      "serverTime", 
      "airdropType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "2"
    ], 
    "filename": "scripts/client/battleground/airdrops.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.airdrops.Airdrops.scheduleLoot

- Kind: method
- Signature: (self, dropID, position, serverTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.Airdrops", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dropID", 
      "position", 
      "serverTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/airdrops.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.airdrops.AirdropsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent", 
    "battleground.airdrops.Airdrops"
  ]
}

### battleground.airdrops.BotAirdrop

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

### battleground.airdrops.BotAirdrop._BotAirdrop__createDeliveryEffect

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop", 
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

### battleground.airdrops.BotAirdrop._BotAirdrop__createMarkerArea

- Kind: method
- Signature: (self, config, equipmentDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop", 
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

### battleground.airdrops.BotAirdrop._BotAirdrop__getEffect

- Kind: method
- Signature: (self, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop", 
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

### battleground.airdrops.BotAirdrop._BotAirdrop__getEquipmentDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop", 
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

### battleground.airdrops.BotAirdrop._BotAirdrop__on3dEffectLoaded

- Kind: method
- Signature: (self, equipmentDescr, effectP, position, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop", 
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

### battleground.airdrops.BotAirdrop._BotAirdrop__onDeliverEffectLoaded

- Kind: method
- Signature: (self, effectP, position, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop", 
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

### battleground.airdrops.BotAirdrop._BotAirdrop__onReplayTimeWarpStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop", 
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

### battleground.airdrops.BotAirdrop._BotAirdrop__removeDeliveryEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop", 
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

### battleground.airdrops.BotAirdrop._BotAirdrop__removeMarkerArea

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop", 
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

### battleground.airdrops.BotAirdrop.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop", 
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

### battleground.airdrops.BotAirdrop.start

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop", 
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

### battleground.airdrops.ClientArenaComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addSyncDataCallback", 
    "destroy", 
    "getSyncDataObjectData", 
    "removeSyncDataCallback", 
    "update"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

### battleground.airdrops.ClientArenaComponent.addSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncDataObjectType", 
      "key", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.airdrops.ClientArenaComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.airdrops.ClientArenaComponent.getSyncDataObjectData

- Kind: method
- Signature: (self, syncDataObjectType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "syncDataObjectType", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.airdrops.ClientArenaComponent.removeSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncDataObjectType", 
      "key", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.airdrops.ClientArenaComponent.update

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateType", 
      "argStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.airdrops.IBattleSessionProvider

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

### battleground.airdrops.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider", 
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

### battleground.airdrops.PlaneLootAirdrop

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DESCEND_TIME", 
    "DROP_ALTITUDE", 
    "FLY_TIME_AFTER_DROP", 
    "FLY_TIME_BEFORE_DROP", 
    "POST_DELIVERY_CARGO_LIFETIME", 
    "_PlaneLootAirdrop__dropCrate", 
    "_PlaneLootAirdrop__dynamicObjectsCache", 
    "_PlaneLootAirdrop__killCargo", 
    "_PlaneLootAirdrop__launchPlane", 
    "_PlaneLootAirdrop__onCargoLoad", 
    "_PlaneLootAirdrop__processFlightEnd", 
    "_PlaneLootAirdrop__sessionProvider", 
    "destroy", 
    "domain", 
    "start"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "battleground.iself_assembler.ISelfAssembler"
  ]
}

### battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__dropCrate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.PlaneLootAirdrop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__killCargo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.PlaneLootAirdrop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__launchPlane

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.PlaneLootAirdrop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__onCargoLoad

- Kind: method
- Signature: (self, cargo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.PlaneLootAirdrop", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cargo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__processFlightEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.PlaneLootAirdrop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.airdrops.PlaneLootAirdrop.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.PlaneLootAirdrop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.airdrops.PlaneLootAirdrop.start

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.PlaneLootAirdrop", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/battleground/loot_drop_object.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battleground.airdrops.AirdropType — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.airdrops.AirdropsComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- battleground.airdrops.AirdropsComponent — INHERITS → battleground.airdrops.Airdrops (Runtime class __bases__)
- battleground.airdrops.Airdrops — DECLARES_METHOD → battleground.airdrops.Airdrops.scheduleBot (Runtime class dictionary)
- battleground.airdrops.Airdrops — DECLARES_METHOD → battleground.airdrops.Airdrops.scheduleLoot (Runtime class dictionary)
- battleground.airdrops.Airdrops — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop._BotAirdrop__createDeliveryEffect (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop._BotAirdrop__createMarkerArea (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop._BotAirdrop__getEffect (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop._BotAirdrop__getEquipmentDescr (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop._BotAirdrop__on3dEffectLoaded (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop._BotAirdrop__onDeliverEffectLoaded (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop._BotAirdrop__onReplayTimeWarpStart (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop._BotAirdrop__removeDeliveryEffect (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop._BotAirdrop__removeMarkerArea (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop.destroy (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop.start (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — INHERITS → battleground.iself_assembler.ISelfAssembler (Runtime class __bases__)
- battleground.airdrops.BotAirdrop — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.airdrops.ClientArenaComponent — DECLARES_METHOD → battleground.airdrops.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- battleground.airdrops.ClientArenaComponent — DECLARES_METHOD → battleground.airdrops.ClientArenaComponent.destroy (Runtime class dictionary)
- battleground.airdrops.ClientArenaComponent — DECLARES_METHOD → battleground.airdrops.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- battleground.airdrops.ClientArenaComponent — DECLARES_METHOD → battleground.airdrops.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- battleground.airdrops.ClientArenaComponent — DECLARES_METHOD → battleground.airdrops.ClientArenaComponent.update (Runtime class dictionary)
- battleground.airdrops.ClientArenaComponent — INHERITS → components_base.component.Component (Runtime class __bases__)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.exit (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.start (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.stop (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_PROPERTY → battleground.airdrops.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battleground.airdrops.IBattleSessionProvider — DECLARES_PROPERTY → battleground.airdrops.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battleground.airdrops.IBattleSessionProvider — DECLARES_PROPERTY → battleground.airdrops.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battleground.airdrops.IBattleSessionProvider — DECLARES_PROPERTY → battleground.airdrops.IBattleSessionProvider.invitations (Runtime property descriptor)
- battleground.airdrops.IBattleSessionProvider — DECLARES_PROPERTY → battleground.airdrops.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battleground.airdrops.IBattleSessionProvider — DECLARES_PROPERTY → battleground.airdrops.IBattleSessionProvider.shared (Runtime property descriptor)
- battleground.airdrops.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.airdrops.PlaneLootAirdrop — DECLARES_METHOD → battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__dropCrate (Runtime class dictionary)
- battleground.airdrops.PlaneLootAirdrop — DECLARES_METHOD → battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__killCargo (Runtime class dictionary)
- battleground.airdrops.PlaneLootAirdrop — DECLARES_METHOD → battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__launchPlane (Runtime class dictionary)
- battleground.airdrops.PlaneLootAirdrop — DECLARES_METHOD → battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__onCargoLoad (Runtime class dictionary)
- battleground.airdrops.PlaneLootAirdrop — DECLARES_METHOD → battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__processFlightEnd (Runtime class dictionary)
- battleground.airdrops.PlaneLootAirdrop — DECLARES_METHOD → battleground.airdrops.PlaneLootAirdrop.destroy (Runtime class dictionary)
- battleground.airdrops.PlaneLootAirdrop — DECLARES_METHOD → battleground.airdrops.PlaneLootAirdrop.start (Runtime class dictionary)
- battleground.airdrops.PlaneLootAirdrop — INHERITS → battleground.iself_assembler.ISelfAssembler (Runtime class __bases__)
- battleground.airdrops.PlaneLootAirdrop — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.airdrops — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:35Z | runtime_introspection | Read-only REPL inventory: 68 symbols and 71 relationships.
