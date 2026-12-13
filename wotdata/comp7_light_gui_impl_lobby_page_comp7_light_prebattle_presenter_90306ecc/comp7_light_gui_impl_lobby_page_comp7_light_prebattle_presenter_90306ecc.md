# comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter runtime API

- Module: comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:45Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "Comp7LightPrebattlePresenter", 
    "IComp7LightController", 
    "IItemsCache", 
    "PrebattlePresenter", 
    "absolute_import", 
    "dependency"
  ]
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.Comp7LightPrebattlePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_Comp7LightPrebattlePresenter__comp7LightController", 
    "_Comp7LightPrebattlePresenter__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_update"
  ], 
  "bases": [
    "gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter"
  ]
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.Comp7LightPrebattlePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.Comp7LightPrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.Comp7LightPrebattlePresenter._update

- Kind: method
- Signature: (self, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.Comp7LightPrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "_PrebattlePresenter__connectionMgr", 
    "_PrebattlePresenter__getBattleStatus", 
    "_PrebattlePresenter__lobbyContext", 
    "_PrebattlePresenter__onControlsDisable", 
    "_PrebattlePresenter__onControlsEnable", 
    "_PrebattlePresenter__onSetPrebattleCoolDown", 
    "_PrebattlePresenter__onUpdatePrbControls", 
    "_PrebattlePresenter__platoonCtrl", 
    "_PrebattlePresenter__processMMActiveTestConfirm", 
    "_PrebattlePresenter__setBattleButtonAlwaysOn", 
    "_PrebattlePresenter__setStates", 
    "_PrebattlePresenter__setVehicleInfo", 
    "_PrebattlePresenter__startBattleHandler", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onAction", 
    "_onArenaCreated", 
    "_onLoading", 
    "_onPlatoonMembersUpdate", 
    "_onPrebattleUpdate", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__getBattleStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onControlsDisable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onControlsEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onSetPrebattleCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onUpdatePrbControls

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__processMMActiveTestConfirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setBattleButtonAlwaysOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setVehicleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__startBattleHandler

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._onAction

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._onArenaCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._onPlatoonMembersUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._onPrebattleUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onArenaJoinFailure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onDequeued

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onEnqueueError

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onEnqueued

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onKickedFromArena

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onKickedFromQueue

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

### comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.Comp7LightPrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.Comp7LightPrebattlePresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.Comp7LightPrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.Comp7LightPrebattlePresenter._update (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.Comp7LightPrebattlePresenter — INHERITS → gui.impl.lobby.page.prebattle_presenter.PrebattlePresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.update (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.items (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__getBattleStatus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onControlsDisable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onControlsEnable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onSetPrebattleCoolDown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__onUpdatePrbControls (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__processMMActiveTestConfirm (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setBattleButtonAlwaysOn (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__setVehicleInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._PrebattlePresenter__startBattleHandler (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._getListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._onAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._onArenaCreated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._onPlatoonMembersUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter._onPrebattleUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onArenaJoinFailure (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onDequeued (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onEnqueueError (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onEnqueued (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onKickedFromArena (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onKickedFromQueue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.onPrbEntitySwitched (Runtime class dictionary)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter.PrebattlePresenter — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- comp7_light.gui.impl.lobby.page.comp7_light_prebattle_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:45Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 63 relationships.
