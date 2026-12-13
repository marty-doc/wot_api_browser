# last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:31Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "IBattleSessionProvider", 
    "LSSoulsCounter", 
    "PointCounterMeta", 
    "absolute_import", 
    "dependency", 
    "isLowPreset", 
    "weakref"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.BATTLE_CTRL_ID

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

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider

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

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_LSSoulsCounter__enableAnimation", 
    "_LSSoulsCounter__onSoulsChanged", 
    "_LSSoulsCounter__sessionProvider", 
    "_dispose", 
    "_onSoulsContainerReady", 
    "_populate"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.PointCounterMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter._LSSoulsCounter__enableAnimation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter._LSSoulsCounter__onSoulsChanged

- Kind: method
- Signature: (self, newCount, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter._onSoulsContainerReady

- Kind: method
- Signature: (self, vehicleSoulsContainer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_enableAnimationS", 
    "as_setSoulsCapS", 
    "as_updateCountS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta.as_enableAnimationS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta.as_setSoulsCapS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta.as_updateCountS

- Kind: method
- Signature: (self, count, reasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.isLowPreset

- Kind: function
- Signature: ()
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

- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter._LSSoulsCounter__enableAnimation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter._LSSoulsCounter__onSoulsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter._onSoulsContainerReady (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.LSSoulsCounter — INHERITS → last_stand.gui.scaleform.daapi.view.meta.PointCounterMeta.PointCounterMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta.as_enableAnimationS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta.as_setSoulsCapS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta.as_updateCountS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel.PointCounterMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.souls_counter_panel — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:31Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 50 relationships.
