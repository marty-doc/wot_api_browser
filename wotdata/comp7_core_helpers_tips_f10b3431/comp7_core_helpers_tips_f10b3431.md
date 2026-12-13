# comp7_core.helpers.tips runtime API

- Module: comp7_core.helpers.tips
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:28Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### comp7_core.helpers.tips

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "Comp7BaseTipsCriteria", 
    "IBattleSessionProvider", 
    "SubMode", 
    "TipsCriteria", 
    "_COMP7_NIGHT_MAPS_TIPS_PATTERN", 
    "_comp7NightMapsTips", 
    "absolute_import", 
    "dependency", 
    "readTips", 
    "typing"
  ]
}

### comp7_core.helpers.tips.Comp7BaseTipsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getRegularTips", 
    "_getSubModeTips", 
    "_getTargetList", 
    "_sessionProvider"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

### comp7_core.helpers.tips.Comp7BaseTipsCriteria._getRegularTips

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.Comp7BaseTipsCriteria"
}

### comp7_core.helpers.tips.Comp7BaseTipsCriteria._getSubModeTips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.Comp7BaseTipsCriteria"
}

### comp7_core.helpers.tips.Comp7BaseTipsCriteria._getTargetList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.Comp7BaseTipsCriteria"
}

### comp7_core.helpers.tips.IBattleSessionProvider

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

### comp7_core.helpers.tips.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.IBattleSessionProvider"
}

### comp7_core.helpers.tips.SubMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "NIGHT_MAPS", 
    "REGULAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_core.helpers.tips.TipsCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ctx", 
    "_findRandomTip", 
    "_getArenaGuiType", 
    "_getTargetList", 
    "_getTipsValidator", 
    "_suitableTipPredicate", 
    "_tipsValidator", 
    "find", 
    "setContext"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.helpers.tips.TipsCriteria._findRandomTip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.TipsCriteria"
}

### comp7_core.helpers.tips.TipsCriteria._getArenaGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.TipsCriteria"
}

### comp7_core.helpers.tips.TipsCriteria._getTargetList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.TipsCriteria"
}

### comp7_core.helpers.tips.TipsCriteria._getTipsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.TipsCriteria"
}

### comp7_core.helpers.tips.TipsCriteria._suitableTipPredicate

- Kind: method
- Signature: (self, tip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.TipsCriteria"
}

### comp7_core.helpers.tips.TipsCriteria.find

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.TipsCriteria"
}

### comp7_core.helpers.tips.TipsCriteria.setContext

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.helpers.tips.TipsCriteria"
}

### comp7_core.helpers.tips._COMP7_NIGHT_MAPS_TIPS_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_core.helpers.tips.readTips

- Kind: function
- Signature: (pattern)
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

- comp7_core.helpers.tips.Comp7BaseTipsCriteria — DECLARES_METHOD → comp7_core.helpers.tips.Comp7BaseTipsCriteria._getRegularTips (Runtime class dictionary)
- comp7_core.helpers.tips.Comp7BaseTipsCriteria — DECLARES_METHOD → comp7_core.helpers.tips.Comp7BaseTipsCriteria._getSubModeTips (Runtime class dictionary)
- comp7_core.helpers.tips.Comp7BaseTipsCriteria — DECLARES_METHOD → comp7_core.helpers.tips.Comp7BaseTipsCriteria._getTargetList (Runtime class dictionary)
- comp7_core.helpers.tips.Comp7BaseTipsCriteria — INHERITS → helpers.tips.TipsCriteria (Runtime class __bases__)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.exit (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.getCtx (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.start (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.stop (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_METHOD → comp7_core.helpers.tips.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.helpers.tips.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.helpers.tips.IBattleSessionProvider.battleCache (Runtime property descriptor)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.helpers.tips.IBattleSessionProvider.dynamic (Runtime property descriptor)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.helpers.tips.IBattleSessionProvider.invitations (Runtime property descriptor)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.helpers.tips.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- comp7_core.helpers.tips.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.helpers.tips.IBattleSessionProvider.shared (Runtime property descriptor)
- comp7_core.helpers.tips.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.helpers.tips.SubMode — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_core.helpers.tips.TipsCriteria — DECLARES_METHOD → comp7_core.helpers.tips.TipsCriteria._findRandomTip (Runtime class dictionary)
- comp7_core.helpers.tips.TipsCriteria — DECLARES_METHOD → comp7_core.helpers.tips.TipsCriteria._getArenaGuiType (Runtime class dictionary)
- comp7_core.helpers.tips.TipsCriteria — DECLARES_METHOD → comp7_core.helpers.tips.TipsCriteria._getTargetList (Runtime class dictionary)
- comp7_core.helpers.tips.TipsCriteria — DECLARES_METHOD → comp7_core.helpers.tips.TipsCriteria._getTipsValidator (Runtime class dictionary)
- comp7_core.helpers.tips.TipsCriteria — DECLARES_METHOD → comp7_core.helpers.tips.TipsCriteria._suitableTipPredicate (Runtime class dictionary)
- comp7_core.helpers.tips.TipsCriteria — DECLARES_METHOD → comp7_core.helpers.tips.TipsCriteria.find (Runtime class dictionary)
- comp7_core.helpers.tips.TipsCriteria — DECLARES_METHOD → comp7_core.helpers.tips.TipsCriteria.setContext (Runtime class dictionary)
- comp7_core.helpers.tips.TipsCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.helpers.tips — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7_core.helpers.tips — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:28Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 51 relationships.
