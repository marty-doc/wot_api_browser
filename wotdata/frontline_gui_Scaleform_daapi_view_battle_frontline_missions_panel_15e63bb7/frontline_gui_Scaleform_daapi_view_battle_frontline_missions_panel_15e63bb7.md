# frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:41Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "FrontlineMissionsPanel", 
    "FrontlineMissionsPanelMeta", 
    "IBattleSessionProvider", 
    "PlayerMission", 
    "absolute_import", 
    "dependency", 
    "math", 
    "time_utils"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_FrontlineMissionsPanel__killTimeCallback", 
    "_FrontlineMissionsPanel__onNearestObjectiveChanged", 
    "_FrontlineMissionsPanel__onPlayerMissionReset", 
    "_FrontlineMissionsPanel__onPlayerMissionTimerSet", 
    "_FrontlineMissionsPanel__onPlayerMissionUpdated", 
    "_FrontlineMissionsPanel__startCountdownTimer", 
    "_FrontlineMissionsPanel__tick", 
    "_dispose", 
    "_populate", 
    "sessionProvider", 
    "start"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.FrontlineMissionsPanelMeta", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__killTimeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__onNearestObjectiveChanged

- Kind: method
- Signature: (self, objID, objDistance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__onPlayerMissionReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__onPlayerMissionTimerSet

- Kind: method
- Signature: (self, timeStamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__onPlayerMissionUpdated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__startCountdownTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setMissionDescriptionValueS", 
    "as_setNearestHQS", 
    "as_setPrimaryMissionS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta.as_setMissionDescriptionValueS

- Kind: method
- Signature: (self, descValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta.as_setNearestHQS

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta.as_setPrimaryMissionS

- Kind: method
- Signature: (self, messageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "PlayerMissionData", 
    "generateData", 
    "isBaseMission", 
    "isEmptyMission", 
    "isObjectivesMission"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission.generateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission.isBaseMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission.isEmptyMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission.isObjectivesMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer.delayCallback (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer.destroy (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer.stopCallback (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta.as_setMissionDescriptionValueS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta.as_setNearestHQS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta.as_setPrimaryMissionS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__killTimeCallback (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__onNearestObjectiveChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__onPlayerMissionReset (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__onPlayerMissionTimerSet (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__onPlayerMissionUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__startCountdownTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__tick (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel — INHERITS → frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.FrontlineMissionsPanelMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission.generateData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission.isBaseMission (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission.isEmptyMission (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission.isObjectivesMission (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel — IMPORTS → BigWorld (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel — IMPORTS → helpers.dependency (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:55Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 68 relationships.
