# gui.impl.lobby.maps_training.maps_training_result_view runtime API

- Module: gui.impl.lobby.maps_training.maps_training_result_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:19Z
- Symbols: 180
- Resources: 0

## Runtime symbols

### gui.impl.lobby.maps_training.maps_training_result_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "ArenaType", 
    "BigWorld", 
    "DoneValueEnum", 
    "IBattleResultsService", 
    "IHangarSpace", 
    "IMapsTrainingController", 
    "MapsTrainingResultModel", 
    "MapsTrainingResultView", 
    "MapsTrainingResultWindow", 
    "R", 
    "SCENARIO_INDEXES", 
    "ViewImpl", 
    "ViewSettings", 
    "Waiting", 
    "WindowFlags", 
    "WindowImpl", 
    "_SECONDS_IN_MINUTE", 
    "backport", 
    "dependency", 
    "g_playerEvents", 
    "getDefaultBonusPacker", 
    "showMapsTrainingPage", 
    "switchHangarOverlaySoundFilter"
  ]
}

### gui.impl.lobby.maps_training.maps_training_result_view.DoneValueEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "DONE", 
    "PARTIALDONE", 
    "UNDONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace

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

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "getConfig", 
    "getPageCtx", 
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle", 
    "isMapsTrainingEnabled", 
    "isMapsTrainingPrbActive", 
    "isValid", 
    "onEnter", 
    "onExit", 
    "onUpdated", 
    "preferences", 
    "requestInitialDataFromServer", 
    "reset", 
    "selectMapsTrainingMode", 
    "selectRandomMode", 
    "setExitSoundState", 
    "setSelectedMap", 
    "setSelectedTeam", 
    "setSelectedVehicle", 
    "showMapsTrainingQueue", 
    "updateSelectedVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.getPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.getSelectedMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.getSelectedTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.isMapsTrainingEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.isMapsTrainingPrbActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.onEnter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.onExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.preferences

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.requestInitialDataFromServer

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.selectMapsTrainingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.setExitSoundState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.setSelectedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.setSelectedTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.setSelectedVehicle

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.showMapsTrainingQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.updateSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_initialize", 
    "getAllTargets", 
    "getDoneValue", 
    "getHangarReady", 
    "getKills", 
    "getMapID", 
    "getMapName", 
    "getModeId", 
    "getRewards", 
    "getRewardsType", 
    "getSelectedScenario", 
    "getSelectedVehicleType", 
    "getTime", 
    "getVehicleImage", 
    "getWasDone", 
    "onClose", 
    "setAllTargets", 
    "setDoneValue", 
    "setHangarReady", 
    "setKills", 
    "setMapID", 
    "setMapName", 
    "setModeId", 
    "setRewards", 
    "setSelectedScenario", 
    "setSelectedVehicleType", 
    "setTime", 
    "setVehicleImage", 
    "setWasDone"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getAllTargets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getDoneValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getHangarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getKills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getMapID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getMapName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getModeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getSelectedScenario

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getSelectedVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getVehicleImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getWasDone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setAllTargets

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setDoneValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setHangarReady

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setKills

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setMapID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setMapName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setModeId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setSelectedScenario

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setSelectedVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setVehicleImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setWasDone

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_MapsTrainingResultView__addListeners", 
    "_MapsTrainingResultView__addRewards", 
    "_MapsTrainingResultView__arenaUniqueID", 
    "_MapsTrainingResultView__getDoneValue", 
    "_MapsTrainingResultView__getDuration", 
    "_MapsTrainingResultView__handleBattleResultsPosted", 
    "_MapsTrainingResultView__isFromNotifications", 
    "_MapsTrainingResultView__onClose", 
    "_MapsTrainingResultView__onDisconnected", 
    "_MapsTrainingResultView__onHangarSpaceCreated", 
    "_MapsTrainingResultView__removeListeners", 
    "_MapsTrainingResultView__setBattleResults", 
    "_MapsTrainingResultView__setHangarReady", 
    "_MapsTrainingResultView__showMapsTrainingPage", 
    "_MapsTrainingResultView__tooltipData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "battleResults", 
    "createToolTip", 
    "hangarSpace", 
    "mapsTrainingController", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__addRewards

- Kind: method
- Signature: (self, model, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__getDoneValue

- Kind: method
- Signature: (vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__getDuration

- Kind: method
- Signature: (vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__handleBattleResultsPosted

- Kind: method
- Signature: (self, reusableInfo, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__onHangarSpaceCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__setBattleResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__setHangarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__showMapsTrainingPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView"
}

### gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultWindow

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

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl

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

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings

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

### gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings"
}

### gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings"
}

### gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings"
}

### gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings"
}

### gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings"
}

### gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings"
}

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

### gui.impl.lobby.maps_training.maps_training_result_view.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.Waiting"
}

### gui.impl.lobby.maps_training.maps_training_result_view.WindowFlags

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

### gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl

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

### gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl"
}

### gui.impl.lobby.maps_training.maps_training_result_view._SECONDS_IN_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.maps_training.maps_training_result_view.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.impl.lobby.maps_training.maps_training_result_view.getDefaultBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.maps_training.maps_training_result_view.showMapsTrainingPage

- Kind: function
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.maps_training.maps_training_result_view.switchHangarOverlaySoundFilter

- Kind: function
- Signature: (on=True)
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

- gui.impl.lobby.maps_training.maps_training_result_view.DoneValueEnum — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.clear (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.fini (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.init (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.postResult (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.getConfig (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.getPageCtx (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.getSelectedMap (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.getSelectedTeam (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.isValid (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.onEnter (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.onExit (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.reset (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.selectRandomMode (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.setExitSoundState (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.setSelectedMap (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.setSelectedTeam (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController.preferences (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.IMapsTrainingController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getAllTargets (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getDoneValue (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getHangarReady (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getKills (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getMapID (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getMapName (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getModeId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getSelectedScenario (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getSelectedVehicleType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getTime (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getVehicleImage (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.getWasDone (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setAllTargets (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setDoneValue (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setHangarReady (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setKills (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setMapID (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setMapName (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setModeId (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setSelectedScenario (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setSelectedVehicleType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setTime (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setVehicleImage (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel.setWasDone (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__addListeners (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__addRewards (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__getDoneValue (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__getDuration (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__handleBattleResultsPosted (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__onClose (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__onDisconnected (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__onHangarSpaceCreated (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__removeListeners (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__setBattleResults (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__setHangarReady (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._MapsTrainingResultView__showMapsTrainingPage (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView.viewModel (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.MapsTrainingResultWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_result_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_result_view — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.maps_training.maps_training_result_view — IMPORTS → ArenaType (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_result_view — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_result_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_result_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:00:06Z | runtime_introspection | Read-only REPL inventory: 180 symbols and 181 relationships.
