# last_stand.gui.sounds runtime API

- Module: last_stand.gui.sounds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:40Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### last_stand.gui.sounds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "ComponentsHolder", 
    "IBattleSessionProvider", 
    "LSArenaPhasesComponent", 
    "SoundComponentBase", 
    "SoundGroups", 
    "absolute_import", 
    "arena_components", 
    "dependency", 
    "getSound2D", 
    "getSoundNotifications", 
    "ls_sound_controller", 
    "playSound", 
    "playVoiceover", 
    "sound_constants", 
    "vehicle_components", 
    "voiceovers"
  ]
}

### last_stand.gui.sounds.BATTLE_CTRL_ID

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

### last_stand.gui.sounds.ComponentsHolder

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

### last_stand.gui.sounds.ComponentsHolder.addComponents

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ComponentsHolder"
}

### last_stand.gui.sounds.ComponentsHolder.call

- Kind: method
- Signature: (self, method, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ComponentsHolder"
}

### last_stand.gui.sounds.ComponentsHolder.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ComponentsHolder"
}

### last_stand.gui.sounds.ComponentsHolder.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.ComponentsHolder"
}

### last_stand.gui.sounds.IBattleSessionProvider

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

### last_stand.gui.sounds.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.LSArenaPhasesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onBattleLoading", 
    "_setupEnvironment", 
    "cleanBCMarkers", 
    "getInstance", 
    "hideVehicleOnMinimap", 
    "isLastPhase", 
    "onCleanBCMarkersRequested", 
    "onDestroy", 
    "onHideVehicleOnMinimap", 
    "onPhaseChanged", 
    "onPhaseTimeChanged", 
    "set_activeEnvironment", 
    "set_activePhase", 
    "set_isBCMarkersCleanupEnabled", 
    "set_timeLeft"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### last_stand.gui.sounds.LSArenaPhasesComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

### last_stand.gui.sounds.LSArenaPhasesComponent._onBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

### last_stand.gui.sounds.LSArenaPhasesComponent._setupEnvironment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

### last_stand.gui.sounds.LSArenaPhasesComponent.cleanBCMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

### last_stand.gui.sounds.LSArenaPhasesComponent.getInstance

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

### last_stand.gui.sounds.LSArenaPhasesComponent.hideVehicleOnMinimap

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

### last_stand.gui.sounds.LSArenaPhasesComponent.isLastPhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

### last_stand.gui.sounds.LSArenaPhasesComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

### last_stand.gui.sounds.LSArenaPhasesComponent.set_activeEnvironment

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

### last_stand.gui.sounds.LSArenaPhasesComponent.set_activePhase

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

### last_stand.gui.sounds.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

### last_stand.gui.sounds.LSArenaPhasesComponent.set_timeLeft

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

### last_stand.gui.sounds.SoundComponentBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_sessionProvider", 
    "arenaPhases", 
    "clearAndDestroy", 
    "lsBattleGuiCtrl", 
    "onAvatarReady", 
    "onDestroy", 
    "parent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.sounds.SoundComponentBase.arenaPhases

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.SoundComponentBase"
}

### last_stand.gui.sounds.SoundComponentBase.clearAndDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.SoundComponentBase"
}

### last_stand.gui.sounds.SoundComponentBase.lsBattleGuiCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.SoundComponentBase"
}

### last_stand.gui.sounds.SoundComponentBase.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.SoundComponentBase"
}

### last_stand.gui.sounds.SoundComponentBase.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.SoundComponentBase"
}

### last_stand.gui.sounds.SoundComponentBase.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.SoundComponentBase"
}

### last_stand.gui.sounds.getSound2D

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.sounds.getSoundNotifications

- Kind: function
- Signature: (avatar=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.sounds.playSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.sounds.playVoiceover

- Kind: function
- Signature: (voiceover)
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

- last_stand.gui.sounds.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.sounds.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.sounds.ComponentsHolder — DECLARES_METHOD → last_stand.gui.sounds.ComponentsHolder.addComponents (Runtime class dictionary)
- last_stand.gui.sounds.ComponentsHolder — DECLARES_METHOD → last_stand.gui.sounds.ComponentsHolder.call (Runtime class dictionary)
- last_stand.gui.sounds.ComponentsHolder — DECLARES_METHOD → last_stand.gui.sounds.ComponentsHolder.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.ComponentsHolder — DECLARES_METHOD → last_stand.gui.sounds.ComponentsHolder.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.ComponentsHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.sounds.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.sounds.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.sounds.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.sounds.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.sounds.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.sounds.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.sounds.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.sounds.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.sounds.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.sounds.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.sounds.SoundComponentBase — DECLARES_METHOD → last_stand.gui.sounds.SoundComponentBase.clearAndDestroy (Runtime class dictionary)
- last_stand.gui.sounds.SoundComponentBase — DECLARES_METHOD → last_stand.gui.sounds.SoundComponentBase.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.SoundComponentBase — DECLARES_METHOD → last_stand.gui.sounds.SoundComponentBase.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.SoundComponentBase — DECLARES_PROPERTY → last_stand.gui.sounds.SoundComponentBase.arenaPhases (Runtime property descriptor)
- last_stand.gui.sounds.SoundComponentBase — DECLARES_PROPERTY → last_stand.gui.sounds.SoundComponentBase.lsBattleGuiCtrl (Runtime property descriptor)
- last_stand.gui.sounds.SoundComponentBase — DECLARES_PROPERTY → last_stand.gui.sounds.SoundComponentBase.parent (Runtime property descriptor)
- last_stand.gui.sounds.SoundComponentBase — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds — IMPORTS → SoundGroups (Runtime module namespace reference)
- last_stand.gui.sounds — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.sounds — IMPORTS → last_stand.gui.sounds.arena_components (Runtime module namespace reference)
- last_stand.gui.sounds — IMPORTS → last_stand.gui.sounds.ls_sound_controller (Runtime module namespace reference)
- last_stand.gui.sounds — IMPORTS → last_stand.gui.sounds.sound_constants (Runtime module namespace reference)
- last_stand.gui.sounds — IMPORTS → last_stand.gui.sounds.vehicle_components (Runtime module namespace reference)
- last_stand.gui.sounds — IMPORTS → last_stand.gui.sounds.voiceovers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:40Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 70 relationships.
