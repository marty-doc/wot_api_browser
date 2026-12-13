# ReloadEffect runtime API

- Module: ReloadEffect
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:33Z
- Symbols: 186
- Resources: 0

## Runtime symbols

### ReloadEffect

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "AutoReload", 
    "BARREL_DEBUG_ENABLED", 
    "BarrelReload", 
    "BigWorld", 
    "CallbackDelayer", 
    "ChargeableBurstReload", 
    "DualGunReload", 
    "ExtraShotClipReload", 
    "ExtraShotClipStates", 
    "GUN_RAMMER_EFFECT_NAME", 
    "GUN_RAMMER_TIME", 
    "IBattleSessionProvider", 
    "LOG_DEBUG", 
    "LoopSequence", 
    "ReloadEffectStrategy", 
    "ReloadEffectsType", 
    "STATIONARY_RELOAD_STATE", 
    "SimpleReload", 
    "SoundGroups", 
    "StationaryReload", 
    "TwinGunReload", 
    "_AutoReloadDesc", 
    "_BarrelReloadDesc", 
    "_CALIBER_RELOAD_SOUND_SWITCH", 
    "_ChargeableBurstReloadDesc", 
    "_DualGunReloadDesc", 
    "_ExtraShotClipReloadDesc", 
    "_GunReload", 
    "_ReloadDesc", 
    "_SimpleReloadDesc", 
    "_StationaryReloadDesc", 
    "_TwinGunReloadDesc", 
    "_createReloadEffectDesc", 
    "_logger", 
    "_needGunRammerEffect", 
    "_playGunRammerEffect", 
    "absolute_import", 
    "copy", 
    "dependency", 
    "division", 
    "effectFromSection", 
    "fabs", 
    "gEffectsDisabled", 
    "isReplayPlayingWithTimeWarp", 
    "logging", 
    "playByInstance", 
    "playByName"
  ]
}

### ReloadEffect.AutoReload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_AutoReload__onAlmostComplete", 
    "_AutoReload__onClipShellLoad", 
    "_AutoReload__onLoadComplete", 
    "_AutoReload__onShellInTheBarrel", 
    "onClipLoad", 
    "reloadEnd", 
    "shotFail", 
    "start", 
    "stop", 
    "updateReloadTime"
  ], 
  "bases": [
    "ReloadEffect._GunReload"
  ]
}

### ReloadEffect.AutoReload._AutoReload__onAlmostComplete

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.AutoReload"
}

### ReloadEffect.AutoReload._AutoReload__onClipShellLoad

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.AutoReload"
}

### ReloadEffect.AutoReload._AutoReload__onLoadComplete

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.AutoReload"
}

### ReloadEffect.AutoReload._AutoReload__onShellInTheBarrel

- Kind: method
- Signature: (self, shellCount, reloadShellCount, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.AutoReload"
}

### ReloadEffect.AutoReload.onClipLoad

- Kind: method
- Signature: (self, timeLeft, shellCount, lastShell, canBeFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.AutoReload"
}

### ReloadEffect.AutoReload.reloadEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.AutoReload"
}

### ReloadEffect.AutoReload.shotFail

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.AutoReload"
}

### ReloadEffect.AutoReload.start

- Kind: method
- Signature: (self, shellReloadTime, alert, shellCount, reloadShellCount, shellID, reloadStart, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.AutoReload"
}

### ReloadEffect.AutoReload.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.AutoReload"
}

### ReloadEffect.AutoReload.updateReloadTime

- Kind: method
- Signature: (self, timeLeft, shellCount, lastShell, canBeFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.AutoReload"
}

### ReloadEffect.BARREL_DEBUG_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### ReloadEffect.BarrelReload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BarrelReload__playStartLongSound", 
    "_startOneShoot", 
    "onClipLoad", 
    "reloadEnd", 
    "shotFail", 
    "start", 
    "stop", 
    "updateReloadTime"
  ], 
  "bases": [
    "ReloadEffect.SimpleReload"
  ]
}

### ReloadEffect.BarrelReload._BarrelReload__playStartLongSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.BarrelReload"
}

### ReloadEffect.BarrelReload._startOneShoot

- Kind: method
- Signature: (self, invokeTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.BarrelReload"
}

### ReloadEffect.BarrelReload.onClipLoad

- Kind: method
- Signature: (self, timeLeft, shellsInClip, lastShell, canBeFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.BarrelReload"
}

### ReloadEffect.BarrelReload.reloadEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.BarrelReload"
}

### ReloadEffect.BarrelReload.shotFail

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.BarrelReload"
}

### ReloadEffect.BarrelReload.start

- Kind: method
- Signature: (self, shellReloadTime, alert, shellCount, reloadShellCount, shellID, reloadStart, clipCapacity, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.BarrelReload"
}

### ReloadEffect.BarrelReload.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.BarrelReload"
}

### ReloadEffect.BarrelReload.updateReloadTime

- Kind: method
- Signature: (self, timeLeft, shellCount, lastShell, canBeFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.BarrelReload"
}

### ReloadEffect.CallbackDelayer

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

### ReloadEffect.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.CallbackDelayer"
}

### ReloadEffect.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.CallbackDelayer"
}

### ReloadEffect.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.CallbackDelayer"
}

### ReloadEffect.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.CallbackDelayer"
}

### ReloadEffect.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.CallbackDelayer"
}

### ReloadEffect.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.CallbackDelayer"
}

### ReloadEffect.ChargeableBurstReload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_ChargeableBurstReload__playDelayedBurstSounds", 
    "_ChargeableBurstReload__playDelayedReloadBetweenBurstSounds", 
    "_ChargeableBurstReload__playLastShellSound", 
    "_ChargeableBurstReload__playNextShellLoadedSound", 
    "_ChargeableBurstReload__playNextShellLoadingSound", 
    "_ChargeableBurstReload__playOneShellSound", 
    "_ChargeableBurstReload__stopCallbacks", 
    "_ChargeableBurstReload__updateBurstActive", 
    "_ChargeableBurstReload__updateBurstShoot", 
    "onAmmoStatesInfoUpdate", 
    "reloadEnd", 
    "start", 
    "stop"
  ], 
  "bases": [
    "ReloadEffect.SimpleReload"
  ]
}

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playDelayedBurstSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playDelayedReloadBetweenBurstSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playLastShellSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playNextShellLoadedSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playNextShellLoadingSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playOneShellSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__stopCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__updateBurstActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

### ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__updateBurstShoot

- Kind: method
- Signature: (self, burstShots, burstCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

### ReloadEffect.ChargeableBurstReload.onAmmoStatesInfoUpdate

- Kind: method
- Signature: (self, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

### ReloadEffect.ChargeableBurstReload.reloadEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

### ReloadEffect.ChargeableBurstReload.start

- Kind: method
- Signature: (self, shellReloadTime, alert, shellCount, reloadShellCount, shellID, reloadStart, clipCapacity, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

### ReloadEffect.ChargeableBurstReload.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ChargeableBurstReload"
}

### ReloadEffect.DualGunReload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_DualGunReload__onAmmoLow", 
    "_DualGunReload__onReloadStart", 
    "reloadEnd", 
    "start", 
    "stop", 
    "stopSoundEffect"
  ], 
  "bases": [
    "ReloadEffect._GunReload"
  ]
}

### ReloadEffect.DualGunReload._DualGunReload__onAmmoLow

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.DualGunReload"
}

### ReloadEffect.DualGunReload._DualGunReload__onReloadStart

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.DualGunReload"
}

### ReloadEffect.DualGunReload.reloadEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.DualGunReload"
}

### ReloadEffect.DualGunReload.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.DualGunReload"
}

### ReloadEffect.DualGunReload.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.DualGunReload"
}

### ReloadEffect.DualGunReload.stopSoundEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.DualGunReload"
}

### ReloadEffect.ExtraShotClipReload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ExtraShotClipReload__playStartLongSound", 
    "_ExtraShotClipReload__reloadLongSound", 
    "_ExtraShotClipReload__startOneShoot", 
    "_calculateReloadFlags", 
    "reloadEnd", 
    "start", 
    "stop"
  ], 
  "bases": [
    "ReloadEffect.SimpleReload"
  ]
}

### ReloadEffect.ExtraShotClipReload._ExtraShotClipReload__playStartLongSound

- Kind: method
- Signature: (self, isClipFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ExtraShotClipReload"
}

### ReloadEffect.ExtraShotClipReload._ExtraShotClipReload__reloadLongSound

- Kind: method
- Signature: (self, alert, reloadShellCount, reloadStart, shellReloadTime, extraReloadState, isClipFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ExtraShotClipReload"
}

### ReloadEffect.ExtraShotClipReload._ExtraShotClipReload__startOneShoot

- Kind: method
- Signature: (self, invokeTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ExtraShotClipReload"
}

### ReloadEffect.ExtraShotClipReload._calculateReloadFlags

- Kind: method
- Signature: (cls, reloadInProgress, _, __, ___, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ExtraShotClipReload"
}

### ReloadEffect.ExtraShotClipReload.reloadEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ExtraShotClipReload"
}

### ReloadEffect.ExtraShotClipReload.start

- Kind: method
- Signature: (self, shellReloadTime, alert, shellCount, reloadShellCount, shellID, reloadStart, clipCapacity, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ExtraShotClipReload"
}

### ReloadEffect.ExtraShotClipReload.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ExtraShotClipReload"
}

### ReloadEffect.ExtraShotClipStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EXTRA_FULL_RELOAD", 
    "FULL_RELOAD_WITH_EXTRA_TIME", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ReloadEffect.GUN_RAMMER_EFFECT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ReloadEffect.GUN_RAMMER_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### ReloadEffect.IBattleSessionProvider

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

### ReloadEffect.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.IBattleSessionProvider"
}

### ReloadEffect.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ReloadEffect.LoopSequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_LoopSequence__generateTimeLine", 
    "_LoopSequence__start", 
    "_LoopSequence__startCallback", 
    "isPlaying", 
    "schedule", 
    "stop"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### ReloadEffect.LoopSequence._LoopSequence__generateTimeLine

- Kind: method
- Signature: (self, loopStartDT, loopDuration, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.LoopSequence"
}

### ReloadEffect.LoopSequence._LoopSequence__start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.LoopSequence"
}

### ReloadEffect.LoopSequence._LoopSequence__startCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.LoopSequence"
}

### ReloadEffect.LoopSequence.isPlaying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.LoopSequence"
}

### ReloadEffect.LoopSequence.schedule

- Kind: method
- Signature: (self, reloadD, shellCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.LoopSequence"
}

### ReloadEffect.LoopSequence.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.LoopSequence"
}

### ReloadEffect.ReloadEffectStrategy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ReloadEffectStrategy__currentReloadEffect", 
    "_ReloadEffectStrategy__gunReloadEffect", 
    "_ReloadEffectStrategy__intuitionReloadEffect", 
    "_ReloadEffectStrategy__reloadInProgress", 
    "_ReloadEffectStrategy__reloadStartEffect", 
    "_ReloadEffectStrategy__sessionProvider", 
    "getGunReloadType", 
    "getRelloadEffect", 
    "onAmmoStatesInfoUpdate", 
    "onClipLoad", 
    "reloadEnd", 
    "shotFail", 
    "start", 
    "stop", 
    "updateReloadTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ReloadEffect.ReloadEffectStrategy._ReloadEffectStrategy__reloadStartEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ReloadEffectStrategy"
}

### ReloadEffect.ReloadEffectStrategy.getGunReloadType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ReloadEffectStrategy"
}

### ReloadEffect.ReloadEffectStrategy.getRelloadEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ReloadEffectStrategy"
}

### ReloadEffect.ReloadEffectStrategy.onAmmoStatesInfoUpdate

- Kind: method
- Signature: (self, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ReloadEffectStrategy"
}

### ReloadEffect.ReloadEffectStrategy.onClipLoad

- Kind: method
- Signature: (self, timeLeft, shellsInClip, lastShell, canBeFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ReloadEffectStrategy"
}

### ReloadEffect.ReloadEffectStrategy.reloadEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ReloadEffectStrategy"
}

### ReloadEffect.ReloadEffectStrategy.shotFail

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ReloadEffectStrategy"
}

### ReloadEffect.ReloadEffectStrategy.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ReloadEffectStrategy"
}

### ReloadEffect.ReloadEffectStrategy.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ReloadEffectStrategy"
}

### ReloadEffect.ReloadEffectStrategy.updateReloadTime

- Kind: method
- Signature: (self, timeLeft, shellCount, lastShell, canBeFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.ReloadEffectStrategy"
}

### ReloadEffect.ReloadEffectsType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AUTO_RELOAD", 
    "BARREL_RELOAD", 
    "CHARGEABLEBURST_RELOAD", 
    "DUALGUN_RELOAD", 
    "EXTRASHOTCLIP_RELOAD", 
    "SIMPLE_RELOAD", 
    "STATIONARY_RELOAD", 
    "TWINGUN_RELOAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ReloadEffect.STATIONARY_RELOAD_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "FINISHING", 
    "FIXING_GUN", 
    "IDLE", 
    "PREPARING", 
    "RELOADING", 
    "TO_RELOADING_STATES", 
    "TRANSITION_STATES", 
    "toString"
  ], 
  "bases": []
}

### ReloadEffect.STATIONARY_RELOAD_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.STATIONARY_RELOAD_STATE"
}

### ReloadEffect.SimpleReload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_SimpleReload__playSound", 
    "onClipLoad", 
    "reloadEnd", 
    "shotFail", 
    "start", 
    "stop", 
    "updateReloadTime"
  ], 
  "bases": [
    "ReloadEffect._GunReload"
  ]
}

### ReloadEffect.SimpleReload._SimpleReload__playSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.SimpleReload"
}

### ReloadEffect.SimpleReload.onClipLoad

- Kind: method
- Signature: (self, timeLeft, shellsInClip, lastShell, canBeFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.SimpleReload"
}

### ReloadEffect.SimpleReload.reloadEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.SimpleReload"
}

### ReloadEffect.SimpleReload.shotFail

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.SimpleReload"
}

### ReloadEffect.SimpleReload.start

- Kind: method
- Signature: (self, shellReloadTime, alert, shellCount, reloadShellCount, shellID, reloadStart, clipCapacity, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.SimpleReload"
}

### ReloadEffect.SimpleReload.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.SimpleReload"
}

### ReloadEffect.SimpleReload.updateReloadTime

- Kind: method
- Signature: (self, timeLeft, shellCount, lastShell, canBeFull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.SimpleReload"
}

### ReloadEffect.StationaryReload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_StationaryReload__playStartLongSound", 
    "_StationaryReload__sessionProvider", 
    "_calculateReloadFlags", 
    "_getStationaryReloadState", 
    "_startOneShoot", 
    "reloadEnd", 
    "start", 
    "stop"
  ], 
  "bases": [
    "ReloadEffect.SimpleReload"
  ]
}

### ReloadEffect.StationaryReload._StationaryReload__playStartLongSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.StationaryReload"
}

### ReloadEffect.StationaryReload._calculateReloadFlags

- Kind: method
- Signature: (cls, reloadInProgress, timeLeft, baseTime, clipCapacity, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.StationaryReload"
}

### ReloadEffect.StationaryReload._getStationaryReloadState

- Kind: method
- Signature: (cls, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.StationaryReload"
}

### ReloadEffect.StationaryReload._startOneShoot

- Kind: method
- Signature: (self, invokeTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.StationaryReload"
}

### ReloadEffect.StationaryReload.reloadEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.StationaryReload"
}

### ReloadEffect.StationaryReload.start

- Kind: method
- Signature: (self, shellReloadTime, alert, shellCount, reloadShellCount, shellID, reloadStart, clipCapacity, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.StationaryReload"
}

### ReloadEffect.StationaryReload.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.StationaryReload"
}

### ReloadEffect.TwinGunReload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_TwinGunReload__onReloadStart", 
    "reloadEnd", 
    "start", 
    "stop"
  ], 
  "bases": [
    "ReloadEffect._GunReload"
  ]
}

### ReloadEffect.TwinGunReload._TwinGunReload__onReloadStart

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.TwinGunReload"
}

### ReloadEffect.TwinGunReload.reloadEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.TwinGunReload"
}

### ReloadEffect.TwinGunReload.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.TwinGunReload"
}

### ReloadEffect.TwinGunReload.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect.TwinGunReload"
}

### ReloadEffect._AutoReloadDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "almostComplete", 
    "almostCompleteT", 
    "ammoLow", 
    "autoLoaderFull", 
    "caliber", 
    "clipShellLoad", 
    "clipShellLoadT", 
    "create", 
    "createIntuitionReload", 
    "duration", 
    "effectType", 
    "lastShellAlert", 
    "reloadStart", 
    "shotFail", 
    "soundEvent"
  ], 
  "bases": [
    "ReloadEffect._ReloadDesc"
  ]
}

### ReloadEffect._AutoReloadDesc.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._AutoReloadDesc"
}

### ReloadEffect._AutoReloadDesc.createIntuitionReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._AutoReloadDesc"
}

### ReloadEffect._BarrelReloadDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ammoLow", 
    "caliber", 
    "create", 
    "createIntuitionReload", 
    "lastShellAlert", 
    "loopShell", 
    "loopShellLast", 
    "shellDt", 
    "shellDtLast", 
    "shellDuration", 
    "startLong", 
    "startLoop", 
    "stopLoop"
  ], 
  "bases": [
    "ReloadEffect._SimpleReloadDesc"
  ]
}

### ReloadEffect._BarrelReloadDesc.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._BarrelReloadDesc"
}

### ReloadEffect._BarrelReloadDesc.createIntuitionReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._BarrelReloadDesc"
}

### ReloadEffect._CALIBER_RELOAD_SOUND_SWITCH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ReloadEffect._ChargeableBurstReloadDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "burstLastShell", 
    "burstLastShellOffset", 
    "burstOneShell", 
    "burstOneShellOffset", 
    "burstReady", 
    "create", 
    "createIntuitionReload", 
    "nextBurstShellLoaded", 
    "nextBurstShellLoadedOffset", 
    "nextBurstShellLoading", 
    "nextBurstShellLoadingOffset"
  ], 
  "bases": [
    "ReloadEffect._SimpleReloadDesc"
  ]
}

### ReloadEffect._ChargeableBurstReloadDesc.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._ChargeableBurstReloadDesc"
}

### ReloadEffect._ChargeableBurstReloadDesc.createIntuitionReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._ChargeableBurstReloadDesc"
}

### ReloadEffect._DualGunReloadDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ammoLowSound", 
    "caliber", 
    "create", 
    "createIntuitionReload", 
    "runTimeDelta", 
    "runTimeDeltaAmmoLow"
  ], 
  "bases": [
    "ReloadEffect._SimpleReloadDesc"
  ]
}

### ReloadEffect._DualGunReloadDesc.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._DualGunReloadDesc"
}

### ReloadEffect._DualGunReloadDesc.createIntuitionReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._DualGunReloadDesc"
}

### ReloadEffect._ExtraShotClipReloadDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "create", 
    "extraShellCancel", 
    "extraShellDtLast", 
    "extraShellFinish", 
    "extraShellStart", 
    "extraShellStopUtility", 
    "extraShellduration"
  ], 
  "bases": [
    "ReloadEffect._BarrelReloadDesc"
  ]
}

### ReloadEffect._ExtraShotClipReloadDesc.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._ExtraShotClipReloadDesc"
}

### ReloadEffect._GunReload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_calculateReloadFlags", 
    "_checkAndPlayGunRammerEffect", 
    "_desc", 
    "_stopGunRammerEffect", 
    "calculateReloadFlags", 
    "getEffectType", 
    "onAmmoStatesInfoUpdate", 
    "stopSoundEffect"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### ReloadEffect._GunReload._calculateReloadFlags

- Kind: method
- Signature: (cls, reloadInProgress, timeLeft, baseTime, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._GunReload"
}

### ReloadEffect._GunReload._checkAndPlayGunRammerEffect

- Kind: method
- Signature: (self, reloadTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._GunReload"
}

### ReloadEffect._GunReload._stopGunRammerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._GunReload"
}

### ReloadEffect._GunReload.calculateReloadFlags

- Kind: method
- Signature: (self, reloadInProgress, timeLeft, baseTime, clipCapacity, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._GunReload"
}

### ReloadEffect._GunReload.getEffectType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._GunReload"
}

### ReloadEffect._GunReload.onAmmoStatesInfoUpdate

- Kind: method
- Signature: (self, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._GunReload"
}

### ReloadEffect._GunReload.stopSoundEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._GunReload"
}

### ReloadEffect._ReloadDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_intuitionOverrides", 
    "create", 
    "createIntuitionReload", 
    "hasUniqueIntuitionReload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ReloadEffect._ReloadDesc.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._ReloadDesc"
}

### ReloadEffect._ReloadDesc.createIntuitionReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._ReloadDesc"
}

### ReloadEffect._ReloadDesc.hasUniqueIntuitionReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._ReloadDesc"
}

### ReloadEffect._SimpleReloadDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "create", 
    "createIntuitionReload", 
    "duration", 
    "effectType", 
    "soundEvent"
  ], 
  "bases": [
    "ReloadEffect._ReloadDesc"
  ]
}

### ReloadEffect._SimpleReloadDesc.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._SimpleReloadDesc"
}

### ReloadEffect._SimpleReloadDesc.createIntuitionReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._SimpleReloadDesc"
}

### ReloadEffect._StationaryReloadDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "ReloadEffect._BarrelReloadDesc"
  ]
}

### ReloadEffect._StationaryReloadDesc.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._StationaryReloadDesc"
}

### ReloadEffect._TwinGunReloadDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "caliber", 
    "create", 
    "createIntuitionReload", 
    "runTimeDeltaOneGun", 
    "runTimeDeltaTwinGun", 
    "twinGunSound"
  ], 
  "bases": [
    "ReloadEffect._SimpleReloadDesc"
  ]
}

### ReloadEffect._TwinGunReloadDesc.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._TwinGunReloadDesc"
}

### ReloadEffect._TwinGunReloadDesc.createIntuitionReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ReloadEffect._TwinGunReloadDesc"
}

### ReloadEffect._createReloadEffectDesc

- Kind: function
- Signature: (eType, dataSection, parentSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ReloadEffect._logger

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

### ReloadEffect._needGunRammerEffect

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ReloadEffect._playGunRammerEffect

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ReloadEffect.copy

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ReloadEffect.effectFromSection

- Kind: function
- Signature: (section, parentSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ReloadEffect.fabs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

fabs(x)

Return the absolute value of the float x.

Attributes JSON:
{
  "callable": true
}

### ReloadEffect.gEffectsDisabled

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ReloadEffect.isReplayPlayingWithTimeWarp

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ReloadEffect.playByInstance

- Kind: function
- Signature: (soundInstance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ReloadEffect.playByName

- Kind: function
- Signature: (soundName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ReloadEffect.AutoReload — DECLARES_METHOD → ReloadEffect.AutoReload._AutoReload__onAlmostComplete (Runtime class dictionary)
- ReloadEffect.AutoReload — DECLARES_METHOD → ReloadEffect.AutoReload._AutoReload__onClipShellLoad (Runtime class dictionary)
- ReloadEffect.AutoReload — DECLARES_METHOD → ReloadEffect.AutoReload._AutoReload__onLoadComplete (Runtime class dictionary)
- ReloadEffect.AutoReload — DECLARES_METHOD → ReloadEffect.AutoReload._AutoReload__onShellInTheBarrel (Runtime class dictionary)
- ReloadEffect.AutoReload — DECLARES_METHOD → ReloadEffect.AutoReload.onClipLoad (Runtime class dictionary)
- ReloadEffect.AutoReload — DECLARES_METHOD → ReloadEffect.AutoReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.AutoReload — DECLARES_METHOD → ReloadEffect.AutoReload.shotFail (Runtime class dictionary)
- ReloadEffect.AutoReload — DECLARES_METHOD → ReloadEffect.AutoReload.start (Runtime class dictionary)
- ReloadEffect.AutoReload — DECLARES_METHOD → ReloadEffect.AutoReload.stop (Runtime class dictionary)
- ReloadEffect.AutoReload — DECLARES_METHOD → ReloadEffect.AutoReload.updateReloadTime (Runtime class dictionary)
- ReloadEffect.AutoReload — INHERITS → ReloadEffect._GunReload (Runtime class __bases__)
- ReloadEffect.BarrelReload — DECLARES_METHOD → ReloadEffect.BarrelReload._BarrelReload__playStartLongSound (Runtime class dictionary)
- ReloadEffect.BarrelReload — DECLARES_METHOD → ReloadEffect.BarrelReload._startOneShoot (Runtime class dictionary)
- ReloadEffect.BarrelReload — DECLARES_METHOD → ReloadEffect.BarrelReload.onClipLoad (Runtime class dictionary)
- ReloadEffect.BarrelReload — DECLARES_METHOD → ReloadEffect.BarrelReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.BarrelReload — DECLARES_METHOD → ReloadEffect.BarrelReload.shotFail (Runtime class dictionary)
- ReloadEffect.BarrelReload — DECLARES_METHOD → ReloadEffect.BarrelReload.start (Runtime class dictionary)
- ReloadEffect.BarrelReload — DECLARES_METHOD → ReloadEffect.BarrelReload.stop (Runtime class dictionary)
- ReloadEffect.BarrelReload — DECLARES_METHOD → ReloadEffect.BarrelReload.updateReloadTime (Runtime class dictionary)
- ReloadEffect.BarrelReload — INHERITS → ReloadEffect.SimpleReload (Runtime class __bases__)
- ReloadEffect.CallbackDelayer — DECLARES_METHOD → ReloadEffect.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- ReloadEffect.CallbackDelayer — DECLARES_METHOD → ReloadEffect.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- ReloadEffect.CallbackDelayer — DECLARES_METHOD → ReloadEffect.CallbackDelayer.delayCallback (Runtime class dictionary)
- ReloadEffect.CallbackDelayer — DECLARES_METHOD → ReloadEffect.CallbackDelayer.destroy (Runtime class dictionary)
- ReloadEffect.CallbackDelayer — DECLARES_METHOD → ReloadEffect.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- ReloadEffect.CallbackDelayer — DECLARES_METHOD → ReloadEffect.CallbackDelayer.stopCallback (Runtime class dictionary)
- ReloadEffect.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playDelayedBurstSounds (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playDelayedReloadBetweenBurstSounds (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playLastShellSound (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playNextShellLoadedSound (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playNextShellLoadingSound (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__playOneShellSound (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__stopCallbacks (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__updateBurstActive (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload._ChargeableBurstReload__updateBurstShoot (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload.onAmmoStatesInfoUpdate (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload.start (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — DECLARES_METHOD → ReloadEffect.ChargeableBurstReload.stop (Runtime class dictionary)
- ReloadEffect.ChargeableBurstReload — INHERITS → ReloadEffect.SimpleReload (Runtime class __bases__)
- ReloadEffect.DualGunReload — DECLARES_METHOD → ReloadEffect.DualGunReload._DualGunReload__onAmmoLow (Runtime class dictionary)
- ReloadEffect.DualGunReload — DECLARES_METHOD → ReloadEffect.DualGunReload._DualGunReload__onReloadStart (Runtime class dictionary)
- ReloadEffect.DualGunReload — DECLARES_METHOD → ReloadEffect.DualGunReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.DualGunReload — DECLARES_METHOD → ReloadEffect.DualGunReload.start (Runtime class dictionary)
- ReloadEffect.DualGunReload — DECLARES_METHOD → ReloadEffect.DualGunReload.stop (Runtime class dictionary)
- ReloadEffect.DualGunReload — DECLARES_METHOD → ReloadEffect.DualGunReload.stopSoundEffect (Runtime class dictionary)
- ReloadEffect.DualGunReload — INHERITS → ReloadEffect._GunReload (Runtime class __bases__)
- ReloadEffect.ExtraShotClipReload — DECLARES_METHOD → ReloadEffect.ExtraShotClipReload._ExtraShotClipReload__playStartLongSound (Runtime class dictionary)
- ReloadEffect.ExtraShotClipReload — DECLARES_METHOD → ReloadEffect.ExtraShotClipReload._ExtraShotClipReload__reloadLongSound (Runtime class dictionary)
- ReloadEffect.ExtraShotClipReload — DECLARES_METHOD → ReloadEffect.ExtraShotClipReload._ExtraShotClipReload__startOneShoot (Runtime class dictionary)
- ReloadEffect.ExtraShotClipReload — DECLARES_METHOD → ReloadEffect.ExtraShotClipReload._calculateReloadFlags (Runtime class dictionary)
- ReloadEffect.ExtraShotClipReload — DECLARES_METHOD → ReloadEffect.ExtraShotClipReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.ExtraShotClipReload — DECLARES_METHOD → ReloadEffect.ExtraShotClipReload.start (Runtime class dictionary)
- ReloadEffect.ExtraShotClipReload — DECLARES_METHOD → ReloadEffect.ExtraShotClipReload.stop (Runtime class dictionary)
- ReloadEffect.ExtraShotClipReload — INHERITS → ReloadEffect.SimpleReload (Runtime class __bases__)
- ReloadEffect.ExtraShotClipStates — INHERITS → __builtin__.object (Runtime class __bases__)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.exit (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.getCtx (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.start (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.stop (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_METHOD → ReloadEffect.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- ReloadEffect.IBattleSessionProvider — DECLARES_PROPERTY → ReloadEffect.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- ReloadEffect.IBattleSessionProvider — DECLARES_PROPERTY → ReloadEffect.IBattleSessionProvider.battleCache (Runtime property descriptor)
- ReloadEffect.IBattleSessionProvider — DECLARES_PROPERTY → ReloadEffect.IBattleSessionProvider.dynamic (Runtime property descriptor)
- ReloadEffect.IBattleSessionProvider — DECLARES_PROPERTY → ReloadEffect.IBattleSessionProvider.invitations (Runtime property descriptor)
- ReloadEffect.IBattleSessionProvider — DECLARES_PROPERTY → ReloadEffect.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- ReloadEffect.IBattleSessionProvider — DECLARES_PROPERTY → ReloadEffect.IBattleSessionProvider.shared (Runtime property descriptor)
- ReloadEffect.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- ReloadEffect.LoopSequence — DECLARES_METHOD → ReloadEffect.LoopSequence._LoopSequence__generateTimeLine (Runtime class dictionary)
- ReloadEffect.LoopSequence — DECLARES_METHOD → ReloadEffect.LoopSequence._LoopSequence__start (Runtime class dictionary)
- ReloadEffect.LoopSequence — DECLARES_METHOD → ReloadEffect.LoopSequence._LoopSequence__startCallback (Runtime class dictionary)
- ReloadEffect.LoopSequence — DECLARES_METHOD → ReloadEffect.LoopSequence.isPlaying (Runtime class dictionary)
- ReloadEffect.LoopSequence — DECLARES_METHOD → ReloadEffect.LoopSequence.schedule (Runtime class dictionary)
- ReloadEffect.LoopSequence — DECLARES_METHOD → ReloadEffect.LoopSequence.stop (Runtime class dictionary)
- ReloadEffect.LoopSequence — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- ReloadEffect.ReloadEffectStrategy — DECLARES_METHOD → ReloadEffect.ReloadEffectStrategy._ReloadEffectStrategy__reloadStartEffect (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy — DECLARES_METHOD → ReloadEffect.ReloadEffectStrategy.getGunReloadType (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy — DECLARES_METHOD → ReloadEffect.ReloadEffectStrategy.getRelloadEffect (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy — DECLARES_METHOD → ReloadEffect.ReloadEffectStrategy.onAmmoStatesInfoUpdate (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy — DECLARES_METHOD → ReloadEffect.ReloadEffectStrategy.onClipLoad (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy — DECLARES_METHOD → ReloadEffect.ReloadEffectStrategy.reloadEnd (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy — DECLARES_METHOD → ReloadEffect.ReloadEffectStrategy.shotFail (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy — DECLARES_METHOD → ReloadEffect.ReloadEffectStrategy.start (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy — DECLARES_METHOD → ReloadEffect.ReloadEffectStrategy.stop (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy — DECLARES_METHOD → ReloadEffect.ReloadEffectStrategy.updateReloadTime (Runtime class dictionary)
- ReloadEffect.ReloadEffectStrategy — INHERITS → __builtin__.object (Runtime class __bases__)
- ReloadEffect.ReloadEffectsType — INHERITS → __builtin__.object (Runtime class __bases__)
- ReloadEffect.STATIONARY_RELOAD_STATE — DECLARES_METHOD → ReloadEffect.STATIONARY_RELOAD_STATE.toString (Runtime class dictionary)
- ReloadEffect.SimpleReload — DECLARES_METHOD → ReloadEffect.SimpleReload._SimpleReload__playSound (Runtime class dictionary)
- ReloadEffect.SimpleReload — DECLARES_METHOD → ReloadEffect.SimpleReload.onClipLoad (Runtime class dictionary)
- ReloadEffect.SimpleReload — DECLARES_METHOD → ReloadEffect.SimpleReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.SimpleReload — DECLARES_METHOD → ReloadEffect.SimpleReload.shotFail (Runtime class dictionary)
- ReloadEffect.SimpleReload — DECLARES_METHOD → ReloadEffect.SimpleReload.start (Runtime class dictionary)
- ReloadEffect.SimpleReload — DECLARES_METHOD → ReloadEffect.SimpleReload.stop (Runtime class dictionary)
- ReloadEffect.SimpleReload — DECLARES_METHOD → ReloadEffect.SimpleReload.updateReloadTime (Runtime class dictionary)
- ReloadEffect.SimpleReload — INHERITS → ReloadEffect._GunReload (Runtime class __bases__)
- ReloadEffect.StationaryReload — DECLARES_METHOD → ReloadEffect.StationaryReload._StationaryReload__playStartLongSound (Runtime class dictionary)
- ReloadEffect.StationaryReload — DECLARES_METHOD → ReloadEffect.StationaryReload._calculateReloadFlags (Runtime class dictionary)
- ReloadEffect.StationaryReload — DECLARES_METHOD → ReloadEffect.StationaryReload._getStationaryReloadState (Runtime class dictionary)
- ReloadEffect.StationaryReload — DECLARES_METHOD → ReloadEffect.StationaryReload._startOneShoot (Runtime class dictionary)
- ReloadEffect.StationaryReload — DECLARES_METHOD → ReloadEffect.StationaryReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.StationaryReload — DECLARES_METHOD → ReloadEffect.StationaryReload.start (Runtime class dictionary)
- ReloadEffect.StationaryReload — DECLARES_METHOD → ReloadEffect.StationaryReload.stop (Runtime class dictionary)
- ReloadEffect.StationaryReload — INHERITS → ReloadEffect.SimpleReload (Runtime class __bases__)
- ReloadEffect.TwinGunReload — DECLARES_METHOD → ReloadEffect.TwinGunReload._TwinGunReload__onReloadStart (Runtime class dictionary)
- ReloadEffect.TwinGunReload — DECLARES_METHOD → ReloadEffect.TwinGunReload.reloadEnd (Runtime class dictionary)
- ReloadEffect.TwinGunReload — DECLARES_METHOD → ReloadEffect.TwinGunReload.start (Runtime class dictionary)
- ReloadEffect.TwinGunReload — DECLARES_METHOD → ReloadEffect.TwinGunReload.stop (Runtime class dictionary)
- ReloadEffect.TwinGunReload — INHERITS → ReloadEffect._GunReload (Runtime class __bases__)
- ReloadEffect._AutoReloadDesc — DECLARES_METHOD → ReloadEffect._AutoReloadDesc.create (Runtime class dictionary)
- ReloadEffect._AutoReloadDesc — DECLARES_METHOD → ReloadEffect._AutoReloadDesc.createIntuitionReload (Runtime class dictionary)
- ReloadEffect._AutoReloadDesc — INHERITS → ReloadEffect._ReloadDesc (Runtime class __bases__)
- ReloadEffect._BarrelReloadDesc — DECLARES_METHOD → ReloadEffect._BarrelReloadDesc.create (Runtime class dictionary)
- ReloadEffect._BarrelReloadDesc — DECLARES_METHOD → ReloadEffect._BarrelReloadDesc.createIntuitionReload (Runtime class dictionary)
- ReloadEffect._BarrelReloadDesc — INHERITS → ReloadEffect._SimpleReloadDesc (Runtime class __bases__)
- ReloadEffect._ChargeableBurstReloadDesc — DECLARES_METHOD → ReloadEffect._ChargeableBurstReloadDesc.create (Runtime class dictionary)
- ReloadEffect._ChargeableBurstReloadDesc — DECLARES_METHOD → ReloadEffect._ChargeableBurstReloadDesc.createIntuitionReload (Runtime class dictionary)
- ReloadEffect._ChargeableBurstReloadDesc — INHERITS → ReloadEffect._SimpleReloadDesc (Runtime class __bases__)
- ReloadEffect._DualGunReloadDesc — DECLARES_METHOD → ReloadEffect._DualGunReloadDesc.create (Runtime class dictionary)
- ReloadEffect._DualGunReloadDesc — DECLARES_METHOD → ReloadEffect._DualGunReloadDesc.createIntuitionReload (Runtime class dictionary)
- ReloadEffect._DualGunReloadDesc — INHERITS → ReloadEffect._SimpleReloadDesc (Runtime class __bases__)
- ReloadEffect._ExtraShotClipReloadDesc — DECLARES_METHOD → ReloadEffect._ExtraShotClipReloadDesc.create (Runtime class dictionary)
- ReloadEffect._ExtraShotClipReloadDesc — INHERITS → ReloadEffect._BarrelReloadDesc (Runtime class __bases__)
- ReloadEffect._GunReload — DECLARES_METHOD → ReloadEffect._GunReload._calculateReloadFlags (Runtime class dictionary)
- ReloadEffect._GunReload — DECLARES_METHOD → ReloadEffect._GunReload._checkAndPlayGunRammerEffect (Runtime class dictionary)
- ReloadEffect._GunReload — DECLARES_METHOD → ReloadEffect._GunReload._stopGunRammerEffect (Runtime class dictionary)
- ReloadEffect._GunReload — DECLARES_METHOD → ReloadEffect._GunReload.calculateReloadFlags (Runtime class dictionary)
- ReloadEffect._GunReload — DECLARES_METHOD → ReloadEffect._GunReload.getEffectType (Runtime class dictionary)
- ReloadEffect._GunReload — DECLARES_METHOD → ReloadEffect._GunReload.onAmmoStatesInfoUpdate (Runtime class dictionary)
- ReloadEffect._GunReload — DECLARES_METHOD → ReloadEffect._GunReload.stopSoundEffect (Runtime class dictionary)
- ReloadEffect._GunReload — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- ReloadEffect._ReloadDesc — DECLARES_METHOD → ReloadEffect._ReloadDesc.create (Runtime class dictionary)
- ReloadEffect._ReloadDesc — DECLARES_METHOD → ReloadEffect._ReloadDesc.createIntuitionReload (Runtime class dictionary)
- ReloadEffect._ReloadDesc — DECLARES_METHOD → ReloadEffect._ReloadDesc.hasUniqueIntuitionReload (Runtime class dictionary)
- ReloadEffect._ReloadDesc — INHERITS → __builtin__.object (Runtime class __bases__)
- ReloadEffect._SimpleReloadDesc — DECLARES_METHOD → ReloadEffect._SimpleReloadDesc.create (Runtime class dictionary)
- ReloadEffect._SimpleReloadDesc — DECLARES_METHOD → ReloadEffect._SimpleReloadDesc.createIntuitionReload (Runtime class dictionary)
- ReloadEffect._SimpleReloadDesc — INHERITS → ReloadEffect._ReloadDesc (Runtime class __bases__)
- ReloadEffect._StationaryReloadDesc — DECLARES_METHOD → ReloadEffect._StationaryReloadDesc.create (Runtime class dictionary)
- ReloadEffect._StationaryReloadDesc — INHERITS → ReloadEffect._BarrelReloadDesc (Runtime class __bases__)
- ReloadEffect._TwinGunReloadDesc — DECLARES_METHOD → ReloadEffect._TwinGunReloadDesc.create (Runtime class dictionary)
- ReloadEffect._TwinGunReloadDesc — DECLARES_METHOD → ReloadEffect._TwinGunReloadDesc.createIntuitionReload (Runtime class dictionary)
- ReloadEffect._TwinGunReloadDesc — INHERITS → ReloadEffect._SimpleReloadDesc (Runtime class __bases__)
- ReloadEffect — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- ReloadEffect — IMPORTS → BigWorld (Runtime module namespace reference)
- ReloadEffect — IMPORTS → SoundGroups (Runtime module namespace reference)
- ReloadEffect — IMPORTS → helpers.dependency (Runtime module namespace reference)
- ReloadEffect — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:33Z | runtime_introspection | Read-only REPL inventory: 186 symbols and 173 relationships.
