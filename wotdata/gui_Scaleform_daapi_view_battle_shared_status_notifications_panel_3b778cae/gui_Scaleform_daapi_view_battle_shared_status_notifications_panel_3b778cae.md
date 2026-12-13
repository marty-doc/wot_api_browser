# gui.Scaleform.daapi.view.battle.shared.status_notifications.panel runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.status_notifications.panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:30Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "CROSSHAIR_VIEW_ID", 
    "IBattleSessionProvider", 
    "MethodsRules", 
    "StatusNotificationTimerPanel", 
    "StatusNotificationsPanelMeta", 
    "_COLORS", 
    "_logger", 
    "absolute_import", 
    "components", 
    "dependency", 
    "g_replayEvents", 
    "gui_event_dispatcher", 
    "isAutoReloadGun", 
    "logging", 
    "replay_components"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.CROSSHAIR_VIEW_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCADE", 
    "POSTMORTEM", 
    "SNIPER", 
    "STRATEGIC", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.delay

- Kind: method
- Signature: (self, delayerName, notification, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.isDelayerProcessed

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.isSkipable

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.processDelayer

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.skip

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.skipListenerNotification

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_DEFAULT_Y_SHIFT", 
    "_StatusNotificationTimerPanel__logDataCollection", 
    "_StatusNotificationTimerPanel__onCollectionUpdated", 
    "_StatusNotificationTimerPanel__onCrosshairViewChanged", 
    "_StatusNotificationTimerPanel__onReplayPaused", 
    "_StatusNotificationTimerPanel__onTimeWarpFinish", 
    "_StatusNotificationTimerPanel__setVerticalOffset", 
    "_VERTICAL_SHIFT_WITH_AUTOLOADER_IN_SNIPER_MODE", 
    "_addListeners", 
    "_addNotificationTimerSetting", 
    "_calcVerticalOffset", 
    "_dispose", 
    "_generateItems", 
    "_generateNotificationTimerSettings", 
    "_getComponentClass", 
    "_onVehicleControlling", 
    "_populate", 
    "_removeListeners", 
    "_sessionProvider", 
    "_updatePanelPosition"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.StatusNotificationsPanelMeta.StatusNotificationsPanelMeta", 
    "gui.shared.utils.MethodsRules.MethodsRules"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__logDataCollection

- Kind: method
- Signature: (cls, vOs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onCollectionUpdated

- Kind: method
- Signature: (self, vOs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onCrosshairViewChanged

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onReplayPaused

- Kind: method
- Signature: (self, isPaused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onTimeWarpFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__setVerticalOffset

- Kind: method
- Signature: (self, verticalOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._addNotificationTimerSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._calcVerticalOffset

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._generateItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._generateNotificationTimerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._getComponentClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._onVehicleControlling

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._updatePanelPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_setDataS", 
    "as_setInitDataS", 
    "as_setSpeedS", 
    "as_setVerticalOffsetS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setDataS

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setSpeedS

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setVerticalOffsetS

- Kind: method
- Signature: (self, offsetY)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel._COLORS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CUSTOM", 
    "GRAY", 
    "GREEN", 
    "GREEN_DISABLED", 
    "LIGHT_BLUE", 
    "ORANGE", 
    "ORANGE_WARNING", 
    "RED", 
    "WHITE", 
    "YELLOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.g_replayEvents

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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.isAutoReloadGun

- Kind: function
- Signature: (gun)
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

- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.CROSSHAIR_VIEW_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.delay (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.isDelayerProcessed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.isSkipable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.processDelayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.skip (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.skipListenerNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__logDataCollection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onCollectionUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onReplayPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onTimeWarpFinish (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__setVerticalOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._addNotificationTimerSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._calcVerticalOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._generateItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._generateNotificationTimerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._getComponentClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._updatePanelPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — INHERITS → gui.Scaleform.daapi.view.meta.StatusNotificationsPanelMeta.StatusNotificationsPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — INHERITS → gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setSpeedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setVerticalOffsetS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel._COLORS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel — EXPOSES_RUNTIME_INSTANCE → ReplayEvents._ReplayEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel — IMPORTS → gui.Scaleform.daapi.view.battle.shared.status_notifications.components (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel — IMPORTS → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel — IMPORTS → gui.battle_control.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:30Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 79 relationships.
