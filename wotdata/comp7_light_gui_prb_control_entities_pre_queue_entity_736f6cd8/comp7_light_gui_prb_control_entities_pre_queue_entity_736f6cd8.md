# comp7_light.gui.prb_control.entities.pre_queue.entity runtime API

- Module: comp7_light.gui.prb_control.entities.pre_queue.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:39Z
- Symbols: 127
- Resources: 0

## Runtime symbols

### comp7_light.gui.prb_control.entities.pre_queue.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "BigWorld", 
    "Comp7LightActionsValidator", 
    "Comp7LightEntity", 
    "Comp7LightEntryPoint", 
    "Comp7LightPermissions", 
    "Comp7LightQueueCtx", 
    "Comp7LightScheduler", 
    "Comp7LightVehiclesWatcher", 
    "Comp7LightViewPresenter", 
    "FUNCTIONAL_FLAG", 
    "IComp7LightController", 
    "LOG_DEBUG", 
    "PREBATTLE_ACTION_NAME", 
    "PRE_QUEUE_JOIN_ERRORS", 
    "PreQueueEntity", 
    "PreQueueEntryPoint", 
    "PreQueueSubscriber", 
    "PrimeTimeStatus", 
    "QUEUE_TYPE", 
    "SelectResult", 
    "SoftException", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "g_prbCtrlEvents", 
    "prequeue_storage_getter", 
    "typing", 
    "vehicleAmmoCheck"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightActionsValidator"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightActionsValidator"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Comp7LightEntity__comp7LightController", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "fini", 
    "getPermissions", 
    "init", 
    "leave", 
    "queue"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.getPermissions

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.queue

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7LightEntryPoint__comp7LightController", 
    "_getUnavailableStates", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntryPoint._getUnavailableStates

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntryPoint"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntryPoint"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7LightPermissions__comp7LightController", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightPermissions"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightQueueCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getVehicleInventoryID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightQueueCtx.getVehicleInventoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightQueueCtx"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_Comp7LightScheduler__checkLeave", 
    "_Comp7LightScheduler__comp7LightController", 
    "_Comp7LightScheduler__doLeave", 
    "_Comp7LightScheduler__update", 
    "fini", 
    "init", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler._Comp7LightScheduler__checkLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler._Comp7LightScheduler__doLeave

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler._Comp7LightScheduler__update

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_Comp7LightVehiclesWatcher__comp7LightController", 
    "_Comp7LightVehiclesWatcher__itemsCache", 
    "_Comp7LightVehiclesWatcher__lobbyContext", 
    "_Comp7LightVehiclesWatcher__onServerSettingsChanged", 
    "_getAllowedVehicleTypes", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher", 
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher._Comp7LightVehiclesWatcher__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher._getAllowedVehicleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher._getValidLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_Comp7LightViewPresenter__app", 
    "_Comp7LightViewPresenter__comp7LightCtrl", 
    "_Comp7LightViewPresenter__isHangarViewLoaded", 
    "_Comp7LightViewPresenter__isViewShown", 
    "_Comp7LightViewPresenter__onViewLoaded", 
    "_Comp7LightViewPresenter__settingsCore", 
    "_Comp7LightViewPresenter__showView", 
    "_Comp7LightViewPresenter__subscribe", 
    "_Comp7LightViewPresenter__unsubscribe", 
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__isHangarViewLoaded

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__isViewShown

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__onViewLoaded

- Kind: method
- Signature: (self, view, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__showView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController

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

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DISABLED", 
    "NOT_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "_validateParentControl", 
    "dequeue", 
    "doAction", 
    "exitFromQueue", 
    "fini", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getPermissions", 
    "getQueueType", 
    "getRequestCtx", 
    "hasLockedState", 
    "init", 
    "isInQueue", 
    "leave", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "queue", 
    "request", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity", 
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError

- Kind: method
- Signature: (self, queueType, errorCode, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_goToEntity", 
    "create", 
    "join", 
    "makeDefCtx", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SelectResult(isProcessed, newEntry)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SelectResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SelectResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.prequeue_storage_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.storages.storage_getter"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.entity.vehicleAmmoCheck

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

- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightActionsValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightActionsValidator._createStateValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightActionsValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightActionsValidator._createVehiclesValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightActionsValidator — INHERITS → gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._createActionsValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._createScheduler (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._doDequeue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._doQueue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._exitFromQueueUI (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._goToQueueUI (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._makeQueueCtxByAction (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.doSelectAction (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.getPermissions (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.leave (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.queue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntryPoint — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntryPoint._getUnavailableStates (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntryPoint — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntryPoint.select (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntryPoint — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightPermissions — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightPermissions.canCreateSquad (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightPermissions — INHERITS → gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightQueueCtx — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightQueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler._Comp7LightScheduler__checkLeave (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler._Comp7LightScheduler__doLeave (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler._Comp7LightScheduler__update (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler.prbDispatcher (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler — INHERITS → gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher._Comp7LightVehiclesWatcher__onServerSettingsChanged (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher._getValidLevels (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher.start (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher.stop (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__isHangarViewLoaded (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__isViewShown (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__onViewLoaded (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__showView (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__subscribe (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__unsubscribe (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__app (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — INHERITS → gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult._make (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult._replace (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.prequeue_storage_getter — INHERITS → gui.prb_control.storages.storage_getter (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- comp7_light.gui.prb_control.entities.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- comp7_light.gui.prb_control.entities.pre_queue.entity — IMPORTS → BigWorld (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.pre_queue.entity — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.pre_queue.entity — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:49Z | runtime_introspection | Read-only REPL inventory: 127 symbols and 131 relationships.
- 2026-12-13T12:16:39Z | runtime_introspection | Read-only REPL inventory: 127 symbols and 131 relationships.
