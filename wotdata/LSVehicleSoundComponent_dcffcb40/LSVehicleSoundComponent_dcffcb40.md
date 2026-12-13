# LSVehicleSoundComponent runtime API

- Module: LSVehicleSoundComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:00Z
- Symbols: 74
- Resources: 0

## Runtime symbols

### LSVehicleSoundComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ATTACK_REASON", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "ComponentsHolder", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "LSCommonEnemySounds", 
    "LSLootSounds", 
    "LSObeliskSounds", 
    "LSVehicleSoundComponent", 
    "OBELISK_ROLE_TAG", 
    "PLAYERS_TEAM", 
    "SoundGroups", 
    "VEHICLE_OBJ_NAME_PATTERN", 
    "_VEHICLE_SOUND_COMPONENTS", 
    "absolute_import", 
    "dependency"
  ]
}

### LSVehicleSoundComponent.ATTACK_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "LS_ABILITY_AOE_DAMAGE", 
    "LS_ABILITY_IGNITE", 
    "LS_ABILITY_VAMPIRE", 
    "LS_BOMBER_EXPLOSION", 
    "LS_DEATH_PIT", 
    "LS_EXTRA_DAMAGE_SITUATIONAL", 
    "LS_LEAVER", 
    "LS_OBELISK_DAMAGE_TRANSFER", 
    "LS_PASSIVE_IGNITE", 
    "LS_PASSIVE_VAMPIRE", 
    "LS_PHASE_TIMER", 
    "LS_SHOT_AOE_DAMAGE", 
    "LS_SHOT_AOE_DRAIN_ENEMY_HP", 
    "LS_SHOT_AOE_STUN", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ATTACK_REASON", 
    "constants_utils.ConstInjector"
  ]
}

### LSVehicleSoundComponent.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### LSVehicleSoundComponent.ComponentsHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addComponents", 
    "call", 
    "onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LSVehicleSoundComponent.ComponentsHolder.addComponents

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.ComponentsHolder"
}

### LSVehicleSoundComponent.ComponentsHolder.call

- Kind: method
- Signature: (self, method, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.ComponentsHolder"
}

### LSVehicleSoundComponent.ComponentsHolder.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.ComponentsHolder"
}

### LSVehicleSoundComponent.ComponentsHolder.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.ComponentsHolder"
}

### LSVehicleSoundComponent.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### LSVehicleSoundComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.DynamicScriptComponent"
}

### LSVehicleSoundComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.DynamicScriptComponent"
}

### LSVehicleSoundComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.DynamicScriptComponent"
}

### LSVehicleSoundComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.DynamicScriptComponent"
}

### LSVehicleSoundComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.DynamicScriptComponent"
}

### LSVehicleSoundComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.DynamicScriptComponent"
}

### LSVehicleSoundComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.DynamicScriptComponent"
}

### LSVehicleSoundComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.DynamicScriptComponent"
}

### LSVehicleSoundComponent.IBattleSessionProvider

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

### LSVehicleSoundComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.IBattleSessionProvider"
}

### LSVehicleSoundComponent.LSCommonEnemySounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onAvatarReady", 
    "onVehicleKilled"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### LSVehicleSoundComponent.LSCommonEnemySounds.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.LSCommonEnemySounds"
}

### LSVehicleSoundComponent.LSCommonEnemySounds.onVehicleKilled

- Kind: method
- Signature: (self, victimID, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.LSCommonEnemySounds"
}

### LSVehicleSoundComponent.LSLootSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onLootSucceed"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### LSVehicleSoundComponent.LSLootSounds.onLootSucceed

- Kind: method
- Signature: (self, lootID, vehicleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.LSLootSounds"
}

### LSVehicleSoundComponent.LSObeliskSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onDamageReceived"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### LSVehicleSoundComponent.LSObeliskSounds.onDamageReceived

- Kind: method
- Signature: (self, attackerID, _, damage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.LSObeliskSounds"
}

### LSVehicleSoundComponent.LSVehicleSoundComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onVehicleKilled", 
    "isEnemy", 
    "lsBattleGuiCtrl", 
    "onDamageReceived", 
    "onDestroy", 
    "onLootFailed", 
    "onLootSucceed", 
    "sessionProvider", 
    "soulsContainer", 
    "soundObject"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSVehicleSoundComponent.LSVehicleSoundComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.LSVehicleSoundComponent"
}

### LSVehicleSoundComponent.LSVehicleSoundComponent._onVehicleKilled

- Kind: method
- Signature: (self, victimID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.LSVehicleSoundComponent"
}

### LSVehicleSoundComponent.LSVehicleSoundComponent.isEnemy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.LSVehicleSoundComponent"
}

### LSVehicleSoundComponent.LSVehicleSoundComponent.lsBattleGuiCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.LSVehicleSoundComponent"
}

### LSVehicleSoundComponent.LSVehicleSoundComponent.onDamageReceived

- Kind: method
- Signature: (self, attackerID, attackReasonID, damage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.LSVehicleSoundComponent"
}

### LSVehicleSoundComponent.LSVehicleSoundComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.LSVehicleSoundComponent"
}

### LSVehicleSoundComponent.LSVehicleSoundComponent.onLootFailed

- Kind: method
- Signature: (self, lootID, vehicleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.LSVehicleSoundComponent"
}

### LSVehicleSoundComponent.LSVehicleSoundComponent.onLootSucceed

- Kind: method
- Signature: (self, lootID, vehicleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleSoundComponent.LSVehicleSoundComponent"
}

### LSVehicleSoundComponent.LSVehicleSoundComponent.soulsContainer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.LSVehicleSoundComponent"
}

### LSVehicleSoundComponent.LSVehicleSoundComponent.soundObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoundComponent.LSVehicleSoundComponent"
}

### LSVehicleSoundComponent.OBELISK_ROLE_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### LSVehicleSoundComponent.PLAYERS_TEAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### LSVehicleSoundComponent.VEHICLE_OBJ_NAME_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- LSVehicleSoundComponent.ATTACK_REASON — INHERITS → constants.ATTACK_REASON (Runtime class __bases__)
- LSVehicleSoundComponent.ATTACK_REASON — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- LSVehicleSoundComponent.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- LSVehicleSoundComponent.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- LSVehicleSoundComponent.ComponentsHolder — DECLARES_METHOD → LSVehicleSoundComponent.ComponentsHolder.addComponents (Runtime class dictionary)
- LSVehicleSoundComponent.ComponentsHolder — DECLARES_METHOD → LSVehicleSoundComponent.ComponentsHolder.call (Runtime class dictionary)
- LSVehicleSoundComponent.ComponentsHolder — DECLARES_METHOD → LSVehicleSoundComponent.ComponentsHolder.onAvatarReady (Runtime class dictionary)
- LSVehicleSoundComponent.ComponentsHolder — DECLARES_METHOD → LSVehicleSoundComponent.ComponentsHolder.onDestroy (Runtime class dictionary)
- LSVehicleSoundComponent.ComponentsHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- LSVehicleSoundComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleSoundComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleSoundComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleSoundComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleSoundComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleSoundComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleSoundComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleSoundComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleSoundComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleSoundComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleSoundComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleSoundComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleSoundComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleSoundComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleSoundComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleSoundComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleSoundComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.start (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleSoundComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleSoundComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleSoundComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleSoundComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleSoundComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleSoundComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- LSVehicleSoundComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleSoundComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- LSVehicleSoundComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- LSVehicleSoundComponent.LSCommonEnemySounds — DECLARES_METHOD → LSVehicleSoundComponent.LSCommonEnemySounds.onAvatarReady (Runtime class dictionary)
- LSVehicleSoundComponent.LSCommonEnemySounds — DECLARES_METHOD → LSVehicleSoundComponent.LSCommonEnemySounds.onVehicleKilled (Runtime class dictionary)
- LSVehicleSoundComponent.LSCommonEnemySounds — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSVehicleSoundComponent.LSLootSounds — DECLARES_METHOD → LSVehicleSoundComponent.LSLootSounds.onLootSucceed (Runtime class dictionary)
- LSVehicleSoundComponent.LSLootSounds — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSVehicleSoundComponent.LSObeliskSounds — DECLARES_METHOD → LSVehicleSoundComponent.LSObeliskSounds.onDamageReceived (Runtime class dictionary)
- LSVehicleSoundComponent.LSObeliskSounds — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSVehicleSoundComponent.LSVehicleSoundComponent — DECLARES_METHOD → LSVehicleSoundComponent.LSVehicleSoundComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleSoundComponent.LSVehicleSoundComponent — DECLARES_METHOD → LSVehicleSoundComponent.LSVehicleSoundComponent._onVehicleKilled (Runtime class dictionary)
- LSVehicleSoundComponent.LSVehicleSoundComponent — DECLARES_METHOD → LSVehicleSoundComponent.LSVehicleSoundComponent.onDamageReceived (Runtime class dictionary)
- LSVehicleSoundComponent.LSVehicleSoundComponent — DECLARES_METHOD → LSVehicleSoundComponent.LSVehicleSoundComponent.onDestroy (Runtime class dictionary)
- LSVehicleSoundComponent.LSVehicleSoundComponent — DECLARES_METHOD → LSVehicleSoundComponent.LSVehicleSoundComponent.onLootFailed (Runtime class dictionary)
- LSVehicleSoundComponent.LSVehicleSoundComponent — DECLARES_METHOD → LSVehicleSoundComponent.LSVehicleSoundComponent.onLootSucceed (Runtime class dictionary)
- LSVehicleSoundComponent.LSVehicleSoundComponent — DECLARES_PROPERTY → LSVehicleSoundComponent.LSVehicleSoundComponent.isEnemy (Runtime property descriptor)
- LSVehicleSoundComponent.LSVehicleSoundComponent — DECLARES_PROPERTY → LSVehicleSoundComponent.LSVehicleSoundComponent.lsBattleGuiCtrl (Runtime property descriptor)
- LSVehicleSoundComponent.LSVehicleSoundComponent — DECLARES_PROPERTY → LSVehicleSoundComponent.LSVehicleSoundComponent.soulsContainer (Runtime property descriptor)
- LSVehicleSoundComponent.LSVehicleSoundComponent — DECLARES_PROPERTY → LSVehicleSoundComponent.LSVehicleSoundComponent.soundObject (Runtime property descriptor)
- LSVehicleSoundComponent.LSVehicleSoundComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleSoundComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- LSVehicleSoundComponent — IMPORTS → SoundGroups (Runtime module namespace reference)
- LSVehicleSoundComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:00Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 75 relationships.
