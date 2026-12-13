# gui.impl.battle.shared.clip.cassette_clip_presenter runtime API

- Module: gui.impl.battle.shared.clip.cassette_clip_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:34Z
- Symbols: 86
- Resources: 0

## Runtime symbols

### gui.impl.battle.shared.clip.cassette_clip_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "CassetteClipModel", 
    "CassetteClipPresenter", 
    "ClipState", 
    "IBattleSessionProvider", 
    "SHELL_QUANTITY_UNKNOWN", 
    "SHELL_SET_RESULT", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "division", 
    "logging", 
    "math", 
    "typing"
  ]
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getBurst", 
    "getClipCapacity", 
    "getClipReloaded", 
    "getClipState", 
    "getQuantityInClip", 
    "setBurst", 
    "setClipCapacity", 
    "setClipReloaded", 
    "setClipState", 
    "setQuantityInClip"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel.getBurst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel.getClipCapacity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel.getClipReloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel.getClipState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel.getQuantityInClip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel.setBurst

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel.setClipCapacity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel.setClipReloaded

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel.setClipState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel.setQuantityInClip

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_CassetteClipPresenter__applyAmmoStock", 
    "_CassetteClipPresenter__applyGunSettings", 
    "_CassetteClipPresenter__computeClipState", 
    "_CassetteClipPresenter__onCurrentShellChanged", 
    "_CassetteClipPresenter__onCurrentShellReset", 
    "_CassetteClipPresenter__onGunSettingsSet", 
    "_CassetteClipPresenter__onShellsUpdated", 
    "_CassetteClipPresenter__sessionProvider", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter._CassetteClipPresenter__applyAmmoStock

- Kind: method
- Signature: (self, quantityInClip, clipState, clipReloaded)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter._CassetteClipPresenter__applyGunSettings

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter._CassetteClipPresenter__computeClipState

- Kind: method
- Signature: (self, quantityInClip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter._CassetteClipPresenter__onCurrentShellChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter._CassetteClipPresenter__onCurrentShellReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter._CassetteClipPresenter__onGunSettingsSet

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter._CassetteClipPresenter__onShellsUpdated

- Kind: method
- Signature: (self, intCD, quantity, quantityInClip, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ClipState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CRITICAL", 
    "NONE", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider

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

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.SHELL_QUANTITY_UNKNOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.SHELL_SET_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ADDED", 
    "CASSETTE_RELOAD", 
    "CURRENT", 
    "UNDEFINED", 
    "UPDATED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent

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

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent"
}

### gui.impl.battle.shared.clip.cassette_clip_presenter._logger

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

- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel._initialize (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel.getBurst (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel.getClipCapacity (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel.getClipReloaded (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel.getClipState (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel.getQuantityInClip (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel.setBurst (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel.setClipCapacity (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel.setClipReloaded (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel.setClipState (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel.setQuantityInClip (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter._CassetteClipPresenter__applyAmmoStock (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter._CassetteClipPresenter__applyGunSettings (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter._CassetteClipPresenter__computeClipState (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter._CassetteClipPresenter__onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter._CassetteClipPresenter__onCurrentShellReset (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter._CassetteClipPresenter__onGunSettingsSet (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter._CassetteClipPresenter__onShellsUpdated (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter._getEvents (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter._initialize (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter — DECLARES_PROPERTY → gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter.viewModel (Runtime property descriptor)
- gui.impl.battle.shared.clip.cassette_clip_presenter.CassetteClipPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ClipState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.shared.clip.cassette_clip_presenter.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.shared.clip.cassette_clip_presenter.SHELL_SET_RESULT — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — DECLARES_METHOD → gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.battle.shared.clip.cassette_clip_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.battle.shared.clip.cassette_clip_presenter — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.battle.shared.clip.cassette_clip_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.battle.shared.clip.cassette_clip_presenter — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.battle.shared.clip.cassette_clip_presenter — IMPORTS → math (Runtime module namespace reference)
- gui.impl.battle.shared.clip.cassette_clip_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:34Z | runtime_introspection | Read-only REPL inventory: 86 symbols and 88 relationships.
