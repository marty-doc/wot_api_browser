# holiday_ops.gui.game_control.gf_notifications_controller runtime API

- Module: holiday_ops.gui.game_control.gf_notifications_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:32Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### holiday_ops.gui.game_control.gf_notifications_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BigWorld", 
    "Event", 
    "FUNCTIONAL_FLAG", 
    "GFNotificationsController", 
    "IGFNotificationsController", 
    "IGlobalListener", 
    "IHangarSpace", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "g_prbLoader", 
    "logging", 
    "partial"
  ]
}

### holiday_ops.gui.game_control.gf_notifications_controller.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_GFNotificationsController__clear", 
    "_GFNotificationsController__doSelectRandomPrb", 
    "_GFNotificationsController__hangarSpace", 
    "_GFNotificationsController__tryCallAction", 
    "fini", 
    "onAvatarBecomePlayer", 
    "onDequeued", 
    "onDisconnected", 
    "onEnqueued", 
    "onLobbyInited", 
    "onPrbEntitySwitched", 
    "selectRandomBattle"
  ], 
  "bases": [
    "holiday_ops.skeletons.game_control.IGFNotificationsController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController._GFNotificationsController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController._GFNotificationsController__doSelectRandomPrb

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController._GFNotificationsController__tryCallAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

### holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IGFNotificationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onBattleQueueStateUpdated", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.game_control.gf_notifications_controller.IGFNotificationsController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IGFNotificationsController"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.gf_notifications_controller.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.gf_notifications_controller.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.gf_notifications_controller._logger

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

### holiday_ops.gui.game_control.gf_notifications_controller.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.game_control.gf_notifications_controller.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.game_control.gf_notifications_controller.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController._GFNotificationsController__clear (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController._GFNotificationsController__doSelectRandomPrb (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController._GFNotificationsController__tryCallAction (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onAvatarBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onDequeued (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onEnqueued (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.onPrbEntitySwitched (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController.selectRandomBattle (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.GFNotificationsController — INHERITS → holiday_ops.skeletons.game_control.IGFNotificationsController (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.IGFNotificationsController — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IGFNotificationsController.selectRandomBattle (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IGFNotificationsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.destroy (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.getAnchorParams (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.init (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.refreshSpace (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.removeVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.spaceLoading (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.updateVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.inited (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.isModelLoaded (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.isPremium (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.space (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.spaceID (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.spaceInited (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.spacePath (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.videoCameraController (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace.visibilityMask (Runtime property descriptor)
- holiday_ops.gui.game_control.gf_notifications_controller.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.gf_notifications_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.gui.game_control.gf_notifications_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- holiday_ops.gui.game_control.gf_notifications_controller — IMPORTS → Event (Runtime module namespace reference)
- holiday_ops.gui.game_control.gf_notifications_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.game_control.gf_notifications_controller — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:32Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 65 relationships.
