# gui.impl.battle.random.hud runtime API

- Module: gui.impl.battle.random.hud
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:33Z
- Symbols: 86
- Resources: 0

## Runtime symbols

### gui.impl.battle.random.hud

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BattleSharedLayoutType", 
    "EVENT_BUS_SCOPE", 
    "HudDisplay", 
    "HudViewModel", 
    "IBattleSessionProvider", 
    "R", 
    "RandomHUDView", 
    "RandomHUDWindow", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "_logger", 
    "absolute_import", 
    "app_settings", 
    "dependency", 
    "events", 
    "logging", 
    "typing"
  ]
}

### gui.impl.battle.random.hud.BattleSharedLayoutType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLE_PAGE", 
    "CROSSHAIR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.random.hud.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.random.hud.HudDisplay

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "NONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.battle.random.hud.HudViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getDisplay", 
    "setDisplay"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.battle.random.hud.HudViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.HudViewModel"
}

### gui.impl.battle.random.hud.HudViewModel.getDisplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.HudViewModel"
}

### gui.impl.battle.random.hud.HudViewModel.setDisplay

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.HudViewModel"
}

### gui.impl.battle.random.hud.IBattleSessionProvider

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

### gui.impl.battle.random.hud.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.IBattleSessionProvider"
}

### gui.impl.battle.random.hud.RandomHUDView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_RandomHUDView__onBattleSessionStop", 
    "_RandomHUDView__onGuiVisibility", 
    "_RandomHUDView__sessionProvider", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents", 
    "_getEvents", 
    "_getListeners", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.battle.random.hud.RandomHUDView._RandomHUDView__onBattleSessionStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.RandomHUDView"
}

### gui.impl.battle.random.hud.RandomHUDView._RandomHUDView__onGuiVisibility

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.RandomHUDView"
}

### gui.impl.battle.random.hud.RandomHUDView._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.RandomHUDView"
}

### gui.impl.battle.random.hud.RandomHUDView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.RandomHUDView"
}

### gui.impl.battle.random.hud.RandomHUDView._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.RandomHUDView"
}

### gui.impl.battle.random.hud.RandomHUDView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.random.hud.RandomHUDView"
}

### gui.impl.battle.random.hud.RandomHUDWindow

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

### gui.impl.battle.random.hud.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.battle.random.hud.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.ViewComponent"
}

### gui.impl.battle.random.hud.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.ViewComponent"
}

### gui.impl.battle.random.hud.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.ViewComponent"
}

### gui.impl.battle.random.hud.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.ViewComponent"
}

### gui.impl.battle.random.hud.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.ViewComponent"
}

### gui.impl.battle.random.hud.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.ViewComponent"
}

### gui.impl.battle.random.hud.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.ViewComponent"
}

### gui.impl.battle.random.hud.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.ViewComponent"
}

### gui.impl.battle.random.hud.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.ViewComponent"
}

### gui.impl.battle.random.hud.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.ViewComponent"
}

### gui.impl.battle.random.hud.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.ViewComponent"
}

### gui.impl.battle.random.hud.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.ViewComponent"
}

### gui.impl.battle.random.hud.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.ViewComponent"
}

### gui.impl.battle.random.hud.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.ViewComponent"
}

### gui.impl.battle.random.hud.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.ViewComponent"
}

### gui.impl.battle.random.hud.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.random.hud.ViewComponent"
}

### gui.impl.battle.random.hud.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.random.hud.ViewComponent"
}

### gui.impl.battle.random.hud.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.ViewComponent"
}

### gui.impl.battle.random.hud.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.ViewComponent"
}

### gui.impl.battle.random.hud.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.ViewComponent"
}

### gui.impl.battle.random.hud.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.ViewComponent"
}

### gui.impl.battle.random.hud.WindowFlags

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

### gui.impl.battle.random.hud.WindowImpl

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

### gui.impl.battle.random.hud.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.WindowImpl"
}

### gui.impl.battle.random.hud.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.WindowImpl"
}

### gui.impl.battle.random.hud.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.WindowImpl"
}

### gui.impl.battle.random.hud.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.WindowImpl"
}

### gui.impl.battle.random.hud.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.random.hud.WindowImpl"
}

### gui.impl.battle.random.hud.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.WindowImpl"
}

### gui.impl.battle.random.hud.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.WindowImpl"
}

### gui.impl.battle.random.hud.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.random.hud.WindowImpl"
}

### gui.impl.battle.random.hud.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.random.hud.WindowImpl"
}

### gui.impl.battle.random.hud._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.battle.random.hud.BattleSharedLayoutType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.random.hud.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.random.hud.HudDisplay — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.battle.random.hud.HudViewModel — DECLARES_METHOD → gui.impl.battle.random.hud.HudViewModel._initialize (Runtime class dictionary)
- gui.impl.battle.random.hud.HudViewModel — DECLARES_METHOD → gui.impl.battle.random.hud.HudViewModel.getDisplay (Runtime class dictionary)
- gui.impl.battle.random.hud.HudViewModel — DECLARES_METHOD → gui.impl.battle.random.hud.HudViewModel.setDisplay (Runtime class dictionary)
- gui.impl.battle.random.hud.HudViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.random.hud.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.random.hud.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.random.hud.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.random.hud.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.random.hud.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.random.hud.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.random.hud.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.random.hud.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.random.hud.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.random.hud.RandomHUDView — DECLARES_METHOD → gui.impl.battle.random.hud.RandomHUDView._RandomHUDView__onBattleSessionStop (Runtime class dictionary)
- gui.impl.battle.random.hud.RandomHUDView — DECLARES_METHOD → gui.impl.battle.random.hud.RandomHUDView._RandomHUDView__onGuiVisibility (Runtime class dictionary)
- gui.impl.battle.random.hud.RandomHUDView — DECLARES_METHOD → gui.impl.battle.random.hud.RandomHUDView._getChildComponents (Runtime class dictionary)
- gui.impl.battle.random.hud.RandomHUDView — DECLARES_METHOD → gui.impl.battle.random.hud.RandomHUDView._getEvents (Runtime class dictionary)
- gui.impl.battle.random.hud.RandomHUDView — DECLARES_METHOD → gui.impl.battle.random.hud.RandomHUDView._getListeners (Runtime class dictionary)
- gui.impl.battle.random.hud.RandomHUDView — DECLARES_PROPERTY → gui.impl.battle.random.hud.RandomHUDView.viewModel (Runtime property descriptor)
- gui.impl.battle.random.hud.RandomHUDView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.battle.random.hud.RandomHUDWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.battle.random.hud.ViewComponent — DECLARES_METHOD → gui.impl.battle.random.hud.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.battle.random.hud.ViewComponent — DECLARES_METHOD → gui.impl.battle.random.hud.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.battle.random.hud.ViewComponent — DECLARES_METHOD → gui.impl.battle.random.hud.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.battle.random.hud.ViewComponent — DECLARES_METHOD → gui.impl.battle.random.hud.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.battle.random.hud.ViewComponent — DECLARES_METHOD → gui.impl.battle.random.hud.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.battle.random.hud.ViewComponent — DECLARES_METHOD → gui.impl.battle.random.hud.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.battle.random.hud.ViewComponent — DECLARES_METHOD → gui.impl.battle.random.hud.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.battle.random.hud.ViewComponent — DECLARES_METHOD → gui.impl.battle.random.hud.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.battle.random.hud.ViewComponent — DECLARES_METHOD → gui.impl.battle.random.hud.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.battle.random.hud.ViewComponent — DECLARES_METHOD → gui.impl.battle.random.hud.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.battle.random.hud.ViewComponent — DECLARES_METHOD → gui.impl.battle.random.hud.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.battle.random.hud.ViewComponent — DECLARES_METHOD → gui.impl.battle.random.hud.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.battle.random.hud.ViewComponent — DECLARES_METHOD → gui.impl.battle.random.hud.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.battle.random.hud.ViewComponent — DECLARES_METHOD → gui.impl.battle.random.hud.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.battle.random.hud.ViewComponent — DECLARES_METHOD → gui.impl.battle.random.hud.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.battle.random.hud.ViewComponent — DECLARES_METHOD → gui.impl.battle.random.hud.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.battle.random.hud.ViewComponent — DECLARES_METHOD → gui.impl.battle.random.hud.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.battle.random.hud.ViewComponent — DECLARES_METHOD → gui.impl.battle.random.hud.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.battle.random.hud.ViewComponent — DECLARES_METHOD → gui.impl.battle.random.hud.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.battle.random.hud.ViewComponent — DECLARES_PROPERTY → gui.impl.battle.random.hud.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.battle.random.hud.ViewComponent — DECLARES_PROPERTY → gui.impl.battle.random.hud.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.battle.random.hud.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.battle.random.hud.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.battle.random.hud.WindowImpl — DECLARES_METHOD → gui.impl.battle.random.hud.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.battle.random.hud.WindowImpl — DECLARES_METHOD → gui.impl.battle.random.hud.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.battle.random.hud.WindowImpl — DECLARES_METHOD → gui.impl.battle.random.hud.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.battle.random.hud.WindowImpl — DECLARES_METHOD → gui.impl.battle.random.hud.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.battle.random.hud.WindowImpl — DECLARES_METHOD → gui.impl.battle.random.hud.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.battle.random.hud.WindowImpl — DECLARES_METHOD → gui.impl.battle.random.hud.WindowImpl.center (Runtime class dictionary)
- gui.impl.battle.random.hud.WindowImpl — DECLARES_METHOD → gui.impl.battle.random.hud.WindowImpl.move (Runtime class dictionary)
- gui.impl.battle.random.hud.WindowImpl — DECLARES_PROPERTY → gui.impl.battle.random.hud.WindowImpl.area (Runtime property descriptor)
- gui.impl.battle.random.hud.WindowImpl — DECLARES_PROPERTY → gui.impl.battle.random.hud.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.battle.random.hud.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.battle.random.hud — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.battle.random.hud — IMPORTS → gui.app_loader.settings (Runtime module namespace reference)
- gui.impl.battle.random.hud — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.battle.random.hud — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.battle.random.hud — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.battle.random.hud — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:33Z | runtime_introspection | Read-only REPL inventory: 86 symbols and 90 relationships.
