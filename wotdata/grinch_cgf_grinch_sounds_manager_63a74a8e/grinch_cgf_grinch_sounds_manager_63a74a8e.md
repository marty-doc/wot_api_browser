# grinch.cgf.grinch_sounds_manager runtime API

- Module: grinch.cgf.grinch_sounds_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:53Z
- Symbols: 82
- Resources: 0

## Runtime symbols

### grinch.cgf.grinch_sounds_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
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
  "attribute_count": 7, 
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
  "attribute_count": 9, 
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
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbackDelayer"
}

### grinch.cgf.grinch_sounds_manager.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbackDelayer"
}

### grinch.cgf.grinch_sounds_manager.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbackDelayer"
}

### grinch.cgf.grinch_sounds_manager.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbackDelayer"
}

### grinch.cgf.grinch_sounds_manager.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbackDelayer"
}

### grinch.cgf.grinch_sounds_manager.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbackDelayer"
}

### grinch.cgf.grinch_sounds_manager.CallbacksSetByID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbacksSetByID"
}

### grinch.cgf.grinch_sounds_manager.CallbacksSetByID.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbacksSetByID"
}

### grinch.cgf.grinch_sounds_manager.CallbacksSetByID.delayCallback

- Kind: method
- Signature: (self, uniqueID, seconds, function, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbacksSetByID"
}

### grinch.cgf.grinch_sounds_manager.CallbacksSetByID.hasDelayedCallbackID

- Kind: method
- Signature: (self, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbacksSetByID"
}

### grinch.cgf.grinch_sounds_manager.CallbacksSetByID.stopCallback

- Kind: method
- Signature: (self, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbacksSetByID"
}

### grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "owner_class": "grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem"
}

### grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem._GameplayEnterSoundSystem__playExitSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem"
}

### grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem._GameplayEnterSoundSystem__playPrebattleVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem"
}

### grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem"
}

### grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem"
}

### grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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
  "owner_class": "grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem"
}

### grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem"
}

### grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem"
}

### grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem.onVehiclePresentsChanged

- Kind: method
- Signature: (self, vehicleID, oldPresents, newPresents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem"
}

### grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem"
}

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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
  "owner_class": "grinch.cgf.grinch_sounds_manager.GrinchMusicSystem"
}

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__onArenaPeriodChange

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GrinchMusicSystem"
}

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__removeCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GrinchMusicSystem"
}

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__resetCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GrinchMusicSystem"
}

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__triggerMusicEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GrinchMusicSystem"
}

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GrinchMusicSystem"
}

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GrinchMusicSystem"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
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
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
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
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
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
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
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
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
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
  "attribute_count": 11, 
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
  "owner_class": "grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem"
}

### grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem.getLanguageSwitch

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem"
}

### grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem.getSwitchGroupName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem"
}

### grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem"
}

### grinch.cgf.grinch_sounds_manager.MusicGiftSpawnEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "attribute_count": 17, 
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
  "owner_class": "grinch.cgf.grinch_sounds_manager.PresentComponent"
}

### grinch.cgf.grinch_sounds_manager.PresentComponent.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sounds_manager.PresentComponent"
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

- 2026-12-12T22:41:53Z | runtime_introspection | Read-only REPL inventory: 82 symbols and 87 relationships.
