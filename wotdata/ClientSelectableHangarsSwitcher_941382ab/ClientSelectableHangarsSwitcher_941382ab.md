# ClientSelectableHangarsSwitcher runtime API

- Module: ClientSelectableHangarsSwitcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:24Z
- Symbols: 98
- Resources: 0

## Runtime symbols

### ClientSelectableHangarsSwitcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_ROYALE_SCENE", 
    "BigWorld", 
    "CameraMovementStates", 
    "CameraRelatedEvents", 
    "ClientSelectableHangarsSwitcher", 
    "ClientSelectableObject", 
    "FESTIVAL_SCENE", 
    "IBattleRoyaleController", 
    "IHangarSpace", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_eventBus", 
    "logging"
  ]
}

### ClientSelectableHangarsSwitcher.BATTLE_ROYALE_SCENE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ClientSelectableHangarsSwitcher.CameraMovementStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FROM_OBJECT", 
    "MOVING_TO_OBJECT", 
    "ON_OBJECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientSelectableHangarsSwitcher.CameraRelatedEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ClientSelectableHangarsSwitcher__clear", 
    "_ClientSelectableHangarsSwitcher__isHangarVehicleEntity", 
    "_ClientSelectableHangarsSwitcher__onCameraEntityUpdated", 
    "_ClientSelectableHangarsSwitcher__selectRandomBattle", 
    "_ClientSelectableHangarsSwitcher__selectRoyaleBattle", 
    "battleRoyale", 
    "hangarSpace", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher"
}

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__isHangarVehicleEntity

- Kind: method
- Signature: (self, entityId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher"
}

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__onCameraEntityUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher"
}

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher"
}

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher"
}

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher"
}

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher"
}

### ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher"
}

### ClientSelectableHangarsSwitcher.ClientSelectableObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_addEdgeDetect", 
    "_delEdgeDetect", 
    "_getCollisionModelsPrereqs", 
    "_getModelHeight", 
    "enabled", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onMouseDown", 
    "onMouseUp", 
    "prerequisites", 
    "setEnable", 
    "setHighlight"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "hangar_selectable_objects.interfaces.ISelectableObject"
  ]
}

### ClientSelectableHangarsSwitcher.ClientSelectableObject._addEdgeDetect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

### ClientSelectableHangarsSwitcher.ClientSelectableObject._delEdgeDetect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

### ClientSelectableHangarsSwitcher.ClientSelectableObject._getCollisionModelsPrereqs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

### ClientSelectableHangarsSwitcher.ClientSelectableObject._getModelHeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

### ClientSelectableHangarsSwitcher.ClientSelectableObject.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

### ClientSelectableHangarsSwitcher.ClientSelectableObject.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

### ClientSelectableHangarsSwitcher.ClientSelectableObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

### ClientSelectableHangarsSwitcher.ClientSelectableObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

### ClientSelectableHangarsSwitcher.ClientSelectableObject.onMouseDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

### ClientSelectableHangarsSwitcher.ClientSelectableObject.onMouseUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

### ClientSelectableHangarsSwitcher.ClientSelectableObject.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

### ClientSelectableHangarsSwitcher.ClientSelectableObject.setEnable

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

### ClientSelectableHangarsSwitcher.ClientSelectableObject.setHighlight

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.ClientSelectableObject"
}

### ClientSelectableHangarsSwitcher.FESTIVAL_SCENE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IBattleRoyaleController"
}

### ClientSelectableHangarsSwitcher.IHangarSpace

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

### ClientSelectableHangarsSwitcher.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableHangarsSwitcher.IHangarSpace"
}

### ClientSelectableHangarsSwitcher._logger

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

- ClientSelectableHangarsSwitcher.CameraMovementStates — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientSelectableHangarsSwitcher.CameraRelatedEvents — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__clear (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__isHangarVehicleEntity (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__onCameraEntityUpdated (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__selectRandomBattle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher._ClientSelectableHangarsSwitcher__selectRoyaleBattle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher.onEnterWorld (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher.onLeaveWorld (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher.onMouseClick (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableHangarsSwitcher — INHERITS → ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject._addEdgeDetect (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject._delEdgeDetect (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject._getCollisionModelsPrereqs (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject._getModelHeight (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject.onEnterWorld (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject.onLeaveWorld (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject.onMouseClick (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject.onMouseDown (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject.onMouseUp (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject.prerequisites (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject.setEnable (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_METHOD → ClientSelectableHangarsSwitcher.ClientSelectableObject.setHighlight (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.ClientSelectableObject.enabled (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — INHERITS → BigWorld.Entity (Runtime class __bases__)
- ClientSelectableHangarsSwitcher.ClientSelectableObject — INHERITS → hangar_selectable_objects.interfaces.ISelectableObject (Runtime class __bases__)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.fightClick (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getModeState (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getQuests (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getStats (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.isActive (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- ClientSelectableHangarsSwitcher.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.destroy (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.getAnchorParams (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.init (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.refreshSpace (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.removeVehicle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.spaceLoading (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.updateVehicle (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_METHOD → ClientSelectableHangarsSwitcher.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.inited (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.isModelLoaded (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.isPremium (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.space (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.spaceID (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.spaceInited (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.spacePath (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.videoCameraController (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — DECLARES_PROPERTY → ClientSelectableHangarsSwitcher.IHangarSpace.visibilityMask (Runtime property descriptor)
- ClientSelectableHangarsSwitcher.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientSelectableHangarsSwitcher — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- ClientSelectableHangarsSwitcher — IMPORTS → BigWorld (Runtime module namespace reference)
- ClientSelectableHangarsSwitcher — IMPORTS → helpers.dependency (Runtime module namespace reference)
- ClientSelectableHangarsSwitcher — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:34Z | runtime_introspection | Read-only REPL inventory: 98 symbols and 100 relationships.
