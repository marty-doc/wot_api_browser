# LSBuffVehicleEffectsComponent runtime API

- Module: LSBuffVehicleEffectsComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:56Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### LSBuffVehicleEffectsComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "DamageFromShotDecoder", 
    "IBattleSessionProvider", 
    "LSBuffSequencesComponent", 
    "LSBuffVehicleEffectsComponent", 
    "StrParam", 
    "VEHICLE_HIT_EFFECT", 
    "absolute_import", 
    "dependency", 
    "groupComponent"
  ]
}

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ShotPoint", 
    "_ENCODED_SEGMENT_BITS", 
    "_PRIMARY_COLLISION_INDEX", 
    "collideHitPoint", 
    "convertComponentIndex", 
    "convertDynCollisionToParentCtx", 
    "encodeHitPoint", 
    "getNetworkIDFromEncodedHitPoint", 
    "getPartIndexByNetworkID", 
    "getPartName", 
    "hasDamaged", 
    "parseDamageStickerHitPoint", 
    "parseHitPoint", 
    "parseHitPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.collideHitPoint

- Kind: method
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.convertComponentIndex

- Kind: method
- Signature: (compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Kind: method
- Signature: (cls, collisionRes, compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.encodeHitPoint

- Kind: method
- Signature: (cls, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Kind: method
- Signature: (cls, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.getPartIndexByNetworkID

- Kind: method
- Signature: (cls, spaceID, networkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.getPartName

- Kind: method
- Signature: (partIndex, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.hasDamaged

- Kind: method
- Signature: (vehicleHitEffectCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.parseDamageStickerHitPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.parseHitPoint

- Kind: method
- Signature: (cls, hitPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.parseHitPoints

- Kind: method
- Signature: (cls, hitPoints, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider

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

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_activateEffects", 
    "_animators", 
    "_checkNode", 
    "_componentConfigs", 
    "_createGameObject", 
    "_deactivateEffects", 
    "_hasAppearance", 
    "_onAppearanceReady", 
    "_onAvatarReady", 
    "_onSniperModeChanged", 
    "_startEffects", 
    "_stopEffects", 
    "_triggerEffects", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "onDestroy"
  ], 
  "bases": [
    "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
  ]
}

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._activateEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._animators

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._checkNode

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._componentConfigs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._createGameObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._deactivateEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._hasAppearance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._onSniperModeChanged

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._startEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._stopEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._triggerEffects

- Kind: method
- Signature: (self, triggerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

### LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_DEATH_MODULE", 
    "_START_TRIGGER", 
    "_guiSessionProvider", 
    "_onAvatarReady", 
    "_onShowDamageFromShot", 
    "_onVehicleKilled", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "onDestroy"
  ], 
  "bases": [
    "LSBuffSequencesComponent.LSBuffSequencesComponent"
  ]
}

### LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent"
}

### LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent._onShowDamageFromShot

- Kind: method
- Signature: (self, attackerID, points, effectsIndex, damageFactor, lastMaterialIsShield)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent"
}

### LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent._onVehicleKilled

- Kind: method
- Signature: (self, victimID, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent"
}

### LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent"
}

### LSBuffVehicleEffectsComponent.StrParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

### LSBuffVehicleEffectsComponent.VEHICLE_HIT_EFFECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ARMOR_NOT_PIERCED", 
    "ARMOR_PIERCED", 
    "ARMOR_PIERCED_DEVICE_DAMAGED", 
    "ARMOR_PIERCED_NO_DAMAGE", 
    "CRITICAL_HIT", 
    "FINAL_RICOCHET", 
    "INTERMEDIATE_RICOCHET", 
    "INVALID", 
    "MAX_CODE", 
    "PIERCED_DAMAGED_HITS", 
    "PIERCED_HITS", 
    "RICOCHETS", 
    "_GROUP_MAPPING", 
    "getEffectGroup"
  ], 
  "bases": []
}

### LSBuffVehicleEffectsComponent.VEHICLE_HIT_EFFECT.getEffectGroup

- Kind: method
- Signature: (cls, hitEffect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleEffectsComponent.VEHICLE_HIT_EFFECT"
}

### LSBuffVehicleEffectsComponent.groupComponent

- Kind: function
- Signature: (**specs)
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

- LSBuffVehicleEffectsComponent.DamageFromShotDecoder — DECLARES_METHOD → LSBuffVehicleEffectsComponent.DamageFromShotDecoder.collideHitPoint (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder — DECLARES_METHOD → LSBuffVehicleEffectsComponent.DamageFromShotDecoder.convertComponentIndex (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder — DECLARES_METHOD → LSBuffVehicleEffectsComponent.DamageFromShotDecoder.convertDynCollisionToParentCtx (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder — DECLARES_METHOD → LSBuffVehicleEffectsComponent.DamageFromShotDecoder.encodeHitPoint (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder — DECLARES_METHOD → LSBuffVehicleEffectsComponent.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder — DECLARES_METHOD → LSBuffVehicleEffectsComponent.DamageFromShotDecoder.getPartIndexByNetworkID (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder — DECLARES_METHOD → LSBuffVehicleEffectsComponent.DamageFromShotDecoder.getPartName (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder — DECLARES_METHOD → LSBuffVehicleEffectsComponent.DamageFromShotDecoder.hasDamaged (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder — DECLARES_METHOD → LSBuffVehicleEffectsComponent.DamageFromShotDecoder.parseDamageStickerHitPoint (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder — DECLARES_METHOD → LSBuffVehicleEffectsComponent.DamageFromShotDecoder.parseHitPoint (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder — DECLARES_METHOD → LSBuffVehicleEffectsComponent.DamageFromShotDecoder.parseHitPoints (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder — INHERITS → __builtin__.object (Runtime class __bases__)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.start (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleEffectsComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSBuffVehicleEffectsComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSBuffVehicleEffectsComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSBuffVehicleEffectsComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSBuffVehicleEffectsComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSBuffVehicleEffectsComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSBuffVehicleEffectsComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._activateEffects (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._checkNode (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._createGameObject (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._deactivateEffects (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._onAppearanceReady (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._onAvatarReady (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._onSniperModeChanged (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._startEffects (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._stopEffects (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._triggerEffects (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent — DECLARES_METHOD → LSBuffVehicleEffectsComponent.LSBuffSequencesComponent.onDestroy (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent — DECLARES_PROPERTY → LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._animators (Runtime property descriptor)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent — DECLARES_PROPERTY → LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._componentConfigs (Runtime property descriptor)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent — DECLARES_PROPERTY → LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._hasAppearance (Runtime property descriptor)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent — INHERITS → last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon (Runtime class __bases__)
- LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent — DECLARES_METHOD → LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent._onAvatarReady (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent — DECLARES_METHOD → LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent._onShowDamageFromShot (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent — DECLARES_METHOD → LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent._onVehicleKilled (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent — DECLARES_METHOD → LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent.onDestroy (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent — INHERITS → LSBuffSequencesComponent.LSBuffSequencesComponent (Runtime class __bases__)
- LSBuffVehicleEffectsComponent.StrParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffVehicleEffectsComponent.VEHICLE_HIT_EFFECT — DECLARES_METHOD → LSBuffVehicleEffectsComponent.VEHICLE_HIT_EFFECT.getEffectGroup (Runtime class dictionary)
- LSBuffVehicleEffectsComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- LSBuffVehicleEffectsComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:56Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 72 relationships.
