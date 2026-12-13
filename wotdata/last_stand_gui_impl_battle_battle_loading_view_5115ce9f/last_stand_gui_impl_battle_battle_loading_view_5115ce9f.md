# last_stand.gui.impl.battle.battle_loading_view runtime API

- Module: last_stand.gui.impl.battle.battle_loading_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:04Z
- Symbols: 90
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.battle.battle_loading_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BattleLoadingView", 
    "BattleLoadingWindow", 
    "EventLoadingViewModel", 
    "IArenaLoadController", 
    "IBattleSessionProvider", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowLayer", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "replaceNoneKwargsModel"
  ]
}

### last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_BattleLoadingView__updateProgress", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_subscribe", 
    "_unsubscribe", 
    "sessionProvider", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

### last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView._BattleLoadingView__updateProgress

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView"
}

### last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView"
}

### last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView"
}

### last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView"
}

### last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView.updateSpaceLoadProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView"
}

### last_stand.gui.impl.battle.battle_loading_view.BattleLoadingWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "sessionProvider"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getCurrentProgress", 
    "setCurrentProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel"
}

### last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel"
}

### last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel.setCurrentProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel"
}

### last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaLoadCompleted", 
    "getCtrlScope", 
    "spaceLoadCompleted", 
    "spaceLoadStarted", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

### last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController"
}

### last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController"
}

### last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController.spaceLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController"
}

### last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController.spaceLoadStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController"
}

### last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController.updateSpaceLoadProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider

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

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### last_stand.gui.impl.battle.battle_loading_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewSettings"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewSettings"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewSettings"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewSettings"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewSettings"
}

### last_stand.gui.impl.battle.battle_loading_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.ViewSettings"
}

### last_stand.gui.impl.battle.battle_loading_view.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.battle.battle_loading_view.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### last_stand.gui.impl.battle.battle_loading_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.WindowImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.WindowImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.WindowImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.WindowImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.WindowImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.WindowImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.WindowImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.WindowImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.battle_loading_view.WindowImpl"
}

### last_stand.gui.impl.battle.battle_loading_view.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.battle.battle_loading_view._logger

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

### last_stand.gui.impl.battle.battle_loading_view.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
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

- last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView._BattleLoadingView__updateProgress (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView._subscribe (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView.updateSpaceLoadProgress (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.BattleLoadingView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.BattleLoadingWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel.getCurrentProgress (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel.setCurrentProgress (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.EventLoadingViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController.arenaLoadCompleted (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController.getCtrlScope (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController.spaceLoadCompleted (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController.spaceLoadStarted (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController.updateSpaceLoadProgress (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IArenaLoadController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.ViewImpl._finalize (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.ViewImpl._onLoading (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createPopOver (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.ViewSettings — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.ViewSettings.clear (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.battle.battle_loading_view.ViewSettings.flags (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.battle.battle_loading_view.ViewSettings.layoutID (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.battle.battle_loading_view.ViewSettings.model (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.battle.battle_loading_view.ViewSettings.proxy (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.battle.battle_loading_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.WindowImpl._onClosed (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.WindowImpl._onMinimize (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.WindowImpl.cascade (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.WindowImpl.center (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.battle.battle_loading_view.WindowImpl.move (Runtime class dictionary)
- last_stand.gui.impl.battle.battle_loading_view.WindowImpl — DECLARES_PROPERTY → last_stand.gui.impl.battle.battle_loading_view.WindowImpl.area (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.WindowImpl — DECLARES_PROPERTY → last_stand.gui.impl.battle.battle_loading_view.WindowImpl.windowModel (Runtime property descriptor)
- last_stand.gui.impl.battle.battle_loading_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.battle.battle_loading_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- last_stand.gui.impl.battle.battle_loading_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.battle.battle_loading_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:04Z | runtime_introspection | Read-only REPL inventory: 90 symbols and 93 relationships.
