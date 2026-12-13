# last_stand.gui.impl.battle.help_view runtime API

- Module: last_stand.gui.impl.battle.help_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:04Z
- Symbols: 137
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.battle.help_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_NAME_SPACE", 
    "HelpView", 
    "HelpWindow", 
    "IAppLoader", 
    "IBattleSessionProvider", 
    "R", 
    "ViewImpl", 
    "ViewModel", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowLayer", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging"
  ]
}

### last_stand.gui.impl.battle.help_view.APP_NAME_SPACE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "RANGE", 
    "SF_BATTLE", 
    "SF_LOBBY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.battle.help_view.HelpView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_appLoader", 
    "_battleApp", 
    "_finalize", 
    "_initialize", 
    "_sessionProvider", 
    "getLayoutId"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.battle.help_view.HelpView._battleApp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.help_view.HelpView"
}

### last_stand.gui.impl.battle.help_view.HelpView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.HelpView"
}

### last_stand.gui.impl.battle.help_view.HelpView._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.HelpView"
}

### last_stand.gui.impl.battle.help_view.HelpView.getLayoutId

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.HelpView"
}

### last_stand.gui.impl.battle.help_view.HelpWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### last_stand.gui.impl.battle.help_view.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.battle.help_view.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

### last_stand.gui.impl.battle.help_view.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

### last_stand.gui.impl.battle.help_view.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

### last_stand.gui.impl.battle.help_view.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

### last_stand.gui.impl.battle.help_view.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

### last_stand.gui.impl.battle.help_view.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

### last_stand.gui.impl.battle.help_view.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

### last_stand.gui.impl.battle.help_view.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

### last_stand.gui.impl.battle.help_view.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

### last_stand.gui.impl.battle.help_view.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

### last_stand.gui.impl.battle.help_view.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

### last_stand.gui.impl.battle.help_view.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

### last_stand.gui.impl.battle.help_view.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

### last_stand.gui.impl.battle.help_view.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

### last_stand.gui.impl.battle.help_view.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

### last_stand.gui.impl.battle.help_view.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

### last_stand.gui.impl.battle.help_view.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

### last_stand.gui.impl.battle.help_view.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

### last_stand.gui.impl.battle.help_view.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IAppLoader"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider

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

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.IBattleSessionProvider"
}

### last_stand.gui.impl.battle.help_view.ViewImpl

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

### last_stand.gui.impl.battle.help_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

### last_stand.gui.impl.battle.help_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

### last_stand.gui.impl.battle.help_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

### last_stand.gui.impl.battle.help_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

### last_stand.gui.impl.battle.help_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

### last_stand.gui.impl.battle.help_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

### last_stand.gui.impl.battle.help_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

### last_stand.gui.impl.battle.help_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

### last_stand.gui.impl.battle.help_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

### last_stand.gui.impl.battle.help_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

### last_stand.gui.impl.battle.help_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

### last_stand.gui.impl.battle.help_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

### last_stand.gui.impl.battle.help_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

### last_stand.gui.impl.battle.help_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewImpl"
}

### last_stand.gui.impl.battle.help_view.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.battle.help_view.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewModel"
}

### last_stand.gui.impl.battle.help_view.ViewSettings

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

### last_stand.gui.impl.battle.help_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewSettings"
}

### last_stand.gui.impl.battle.help_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewSettings"
}

### last_stand.gui.impl.battle.help_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewSettings"
}

### last_stand.gui.impl.battle.help_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewSettings"
}

### last_stand.gui.impl.battle.help_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewSettings"
}

### last_stand.gui.impl.battle.help_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.battle.help_view.ViewSettings"
}

### last_stand.gui.impl.battle.help_view.WindowFlags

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

### last_stand.gui.impl.battle.help_view.WindowImpl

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

### last_stand.gui.impl.battle.help_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.WindowImpl"
}

### last_stand.gui.impl.battle.help_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.WindowImpl"
}

### last_stand.gui.impl.battle.help_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.WindowImpl"
}

### last_stand.gui.impl.battle.help_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.WindowImpl"
}

### last_stand.gui.impl.battle.help_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.help_view.WindowImpl"
}

### last_stand.gui.impl.battle.help_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.WindowImpl"
}

### last_stand.gui.impl.battle.help_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.WindowImpl"
}

### last_stand.gui.impl.battle.help_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.battle.help_view.WindowImpl"
}

### last_stand.gui.impl.battle.help_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.battle.help_view.WindowImpl"
}

### last_stand.gui.impl.battle.help_view.WindowLayer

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

### last_stand.gui.impl.battle.help_view._logger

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

- last_stand.gui.impl.battle.help_view.APP_NAME_SPACE — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.HelpView — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.HelpView._finalize (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.HelpView — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.HelpView._initialize (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.HelpView — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.HelpView.getLayoutId (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.HelpView — DECLARES_PROPERTY → last_stand.gui.impl.battle.help_view.HelpView._battleApp (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.HelpView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.HelpWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IAppLoader.attachCursor (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IAppLoader.changeSpace (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IAppLoader.createBattle (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IAppLoader.createLobby (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IAppLoader.destroyBattle (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IAppLoader.destroyLobby (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IAppLoader.detachCursor (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IAppLoader.fini (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IAppLoader.getApp (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IAppLoader.getAppStateID (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IAppLoader.getSpaceID (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IAppLoader.handleKey (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IAppLoader.init (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IAppLoader.showLobby (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IAppLoader.syncCursor (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.impl.battle.help_view.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewImpl._finalize (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewImpl._onLoading (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewImpl.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewImpl.createPopOver (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewImpl.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._addArrayProperty (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._addBoolProperty (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._addCommand (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._addMapProperty (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._addNumberProperty (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._addProperty (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._addRealProperty (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._addResourceProperty (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._addStringProperty (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._addViewModelProperty (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._addViewProperty (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._getArray (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._getBool (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._getMap (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._getNumber (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._getReal (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._getResource (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._getString (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._getValue (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._getView (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._getViewModel (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._setArray (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._setBool (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._setMap (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._setNumber (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._setReal (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._setResource (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._setString (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._setValue (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._setView (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel._setViewModel (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel.commit (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel.hold (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel.rollback (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewModel.transaction (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.ViewSettings — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.ViewSettings.clear (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.battle.help_view.ViewSettings.flags (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.battle.help_view.ViewSettings.layoutID (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.battle.help_view.ViewSettings.model (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.battle.help_view.ViewSettings.proxy (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.battle.help_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.WindowImpl._onClosed (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.WindowImpl._onMinimize (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.WindowImpl.cascade (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.WindowImpl.center (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.battle.help_view.WindowImpl.move (Runtime class dictionary)
- last_stand.gui.impl.battle.help_view.WindowImpl — DECLARES_PROPERTY → last_stand.gui.impl.battle.help_view.WindowImpl.area (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.WindowImpl — DECLARES_PROPERTY → last_stand.gui.impl.battle.help_view.WindowImpl.windowModel (Runtime property descriptor)
- last_stand.gui.impl.battle.help_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.battle.help_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- last_stand.gui.impl.battle.help_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.battle.help_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:04Z | runtime_introspection | Read-only REPL inventory: 137 symbols and 140 relationships.
