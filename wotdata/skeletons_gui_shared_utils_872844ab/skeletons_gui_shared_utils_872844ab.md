# skeletons.gui.shared.utils runtime API

- Module: skeletons.gui.shared.utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:05Z
- Symbols: 117
- Resources: 0

## Runtime symbols

### skeletons.gui.shared.utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "Dict", 
    "IHangarSpace", 
    "IHangarSpaceReloader", 
    "IItemsRequester", 
    "IRaresCache", 
    "Optional", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "requesters"
  ]
}

### skeletons.gui.shared.utils.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### skeletons.gui.shared.utils.IHangarSpace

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

### skeletons.gui.shared.utils.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace"
}

### skeletons.gui.shared.utils.IHangarSpaceReloader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "changeHangarSpace", 
    "destroy", 
    "hangarSpacePath", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.shared.utils.IHangarSpaceReloader.changeHangarSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpaceReloader"
}

### skeletons.gui.shared.utils.IHangarSpaceReloader.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpaceReloader"
}

### skeletons.gui.shared.utils.IHangarSpaceReloader.hangarSpacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IHangarSpaceReloader"
}

### skeletons.gui.shared.utils.IHangarSpaceReloader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpaceReloader"
}

### skeletons.gui.shared.utils.IItemsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 69, 
  "attribute_names": [
    "achievements20", 
    "anonymizer", 
    "badges", 
    "battlePass", 
    "battleRoyale", 
    "blueprints", 
    "challenges", 
    "doesVehicleExist", 
    "dossiers", 
    "epicMetaGame", 
    "festivity", 
    "freeTankmenBerthsCount", 
    "gameRestrictions", 
    "getAccountDossier", 
    "getBadgeByID", 
    "getBadges", 
    "getBattleRoyaleStats", 
    "getClanInfo", 
    "getCrewSkin", 
    "getDismissedTankmen", 
    "getDogTag", 
    "getInventoryTankmen", 
    "getInventoryTankmenRO", 
    "getItem", 
    "getItemByCD", 
    "getItems", 
    "getItemsAsync", 
    "getLayout", 
    "getLayoutState", 
    "getLayoutsVehicleCopy", 
    "getPreviousItem", 
    "getReceivedBadges", 
    "getServiceRecordCustomization", 
    "getStockVehicle", 
    "getStyles", 
    "getTankman", 
    "getTankmanDossier", 
    "getTankmen", 
    "getTypedItemsByCDs", 
    "getVehPostProgression", 
    "getVehicle", 
    "getVehicleCopy", 
    "getVehicleCopyByCD", 
    "getVehicleDossier", 
    "getVehicleDossiersIterator", 
    "getVehicles", 
    "getWTR", 
    "giftSystem", 
    "goodies", 
    "hasAnyTmanInBarracks", 
    "invalidateCache", 
    "inventory", 
    "onDisconnected", 
    "petSystem", 
    "ranked", 
    "recycleBin", 
    "removeUnsuitableTankmen", 
    "requestUserDossier", 
    "requestUserVehicleDossier", 
    "sessionStats", 
    "shop", 
    "stats", 
    "tankmenInBarracksCount", 
    "tankmenStatsCache", 
    "tokens", 
    "unloadUserDossier", 
    "vehicleRotation"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### skeletons.gui.shared.utils.IItemsRequester.achievements20

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.anonymizer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.badges

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.battlePass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.battleRoyale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.blueprints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.challenges

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.doesVehicleExist

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.dossiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.epicMetaGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.festivity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.freeTankmenBerthsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.gameRestrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getBadgeByID

- Kind: method
- Signature: (self, badgeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getBadges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getBattleRoyaleStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getClanInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getCrewSkin

- Kind: method
- Signature: (self, skinID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getDismissedTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getDogTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getInventoryTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getInventoryTankmenRO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getItem

- Kind: method
- Signature: (self, itemTypeID, nationID, innationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getItemByCD

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getItemsAsync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getLayout

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getLayoutState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getLayoutsVehicleCopy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getPreviousItem

- Kind: method
- Signature: (self, itemTypeID, invDataIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getReceivedBadges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getServiceRecordCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getStockVehicle

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getTankman

- Kind: method
- Signature: (self, tmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getTankmanDossier

- Kind: method
- Signature: (self, tmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemType, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getVehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getVehicle

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getVehicleCopy

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getVehicleCopyByCD

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getVehicleDossiersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.getWTR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.giftSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.goodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.hasAnyTmanInBarracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.invalidateCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.inventory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.petSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.ranked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.recycleBin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.removeUnsuitableTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.requestUserDossier

- Kind: method
- Signature: (self, databaseID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.requestUserVehicleDossier

- Kind: method
- Signature: (self, databaseID, vehTypeCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.sessionStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.shop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.stats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.tankmenInBarracksCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.tankmenStatsCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.tokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.unloadUserDossier

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IItemsRequester.vehicleRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester"
}

### skeletons.gui.shared.utils.IRaresCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "getAchievementImageUrl", 
    "getConditions", 
    "getDescription", 
    "getHeroInfo", 
    "getImageData", 
    "getTitle", 
    "isLocallyLoaded", 
    "onImageReceived", 
    "onTextReceived", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.shared.utils.IRaresCache.getAchievementImageUrl

- Kind: method
- Signature: (self, imgType, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache"
}

### skeletons.gui.shared.utils.IRaresCache.getConditions

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache"
}

### skeletons.gui.shared.utils.IRaresCache.getDescription

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache"
}

### skeletons.gui.shared.utils.IRaresCache.getHeroInfo

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache"
}

### skeletons.gui.shared.utils.IRaresCache.getImageData

- Kind: method
- Signature: (self, imgType, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache"
}

### skeletons.gui.shared.utils.IRaresCache.getTitle

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache"
}

### skeletons.gui.shared.utils.IRaresCache.isLocallyLoaded

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache"
}

### skeletons.gui.shared.utils.IRaresCache.request

- Kind: method
- Signature: (self, listOfIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache"
}

### skeletons.gui.shared.utils.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.gui.shared.utils.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- skeletons.gui.shared.utils.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- skeletons.gui.shared.utils.IHangarSpaceReloader — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpaceReloader.changeHangarSpace (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpaceReloader — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpaceReloader.destroy (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpaceReloader — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpaceReloader.init (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpaceReloader — DECLARES_PROPERTY → skeletons.gui.shared.utils.IHangarSpaceReloader.hangarSpacePath (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpaceReloader — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpace.destroy (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpace.getAnchorParams (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpace.init (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpace.refreshSpace (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpace.removeVehicle (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpace.spaceLoading (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpace.updateVehicle (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_METHOD → skeletons.gui.shared.utils.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_PROPERTY → skeletons.gui.shared.utils.IHangarSpace.inited (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_PROPERTY → skeletons.gui.shared.utils.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_PROPERTY → skeletons.gui.shared.utils.IHangarSpace.isModelLoaded (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_PROPERTY → skeletons.gui.shared.utils.IHangarSpace.isPremium (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_PROPERTY → skeletons.gui.shared.utils.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_PROPERTY → skeletons.gui.shared.utils.IHangarSpace.space (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_PROPERTY → skeletons.gui.shared.utils.IHangarSpace.spaceID (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_PROPERTY → skeletons.gui.shared.utils.IHangarSpace.spaceInited (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_PROPERTY → skeletons.gui.shared.utils.IHangarSpace.spacePath (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_PROPERTY → skeletons.gui.shared.utils.IHangarSpace.videoCameraController (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace — DECLARES_PROPERTY → skeletons.gui.shared.utils.IHangarSpace.visibilityMask (Runtime property descriptor)
- skeletons.gui.shared.utils.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.doesVehicleExist (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.freeTankmenBerthsCount (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getAccountDossier (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getBadgeByID (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getBadges (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getBattleRoyaleStats (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getClanInfo (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getCrewSkin (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getDismissedTankmen (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getDogTag (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getInventoryTankmen (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getInventoryTankmenRO (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getItem (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getItemByCD (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getItems (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getItemsAsync (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getLayout (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getLayoutState (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getLayoutsVehicleCopy (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getPreviousItem (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getReceivedBadges (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getServiceRecordCustomization (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getStockVehicle (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getStyles (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getTankman (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getTankmanDossier (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getTankmen (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getTypedItemsByCDs (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getVehPostProgression (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getVehicle (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getVehicleCopy (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getVehicleCopyByCD (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getVehicleDossier (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getVehicleDossiersIterator (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getVehicles (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.getWTR (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.hasAnyTmanInBarracks (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.invalidateCache (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.onDisconnected (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.removeUnsuitableTankmen (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.requestUserDossier (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.requestUserVehicleDossier (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.tankmenInBarracksCount (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.utils.IItemsRequester.unloadUserDossier (Runtime class dictionary)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.achievements20 (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.anonymizer (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.badges (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.battlePass (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.battleRoyale (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.blueprints (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.challenges (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.dossiers (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.epicMetaGame (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.festivity (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.gameRestrictions (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.giftSystem (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.goodies (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.inventory (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.petSystem (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.ranked (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.recycleBin (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.sessionStats (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.shop (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.stats (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.tankmenStatsCache (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.tokens (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.utils.IItemsRequester.vehicleRotation (Runtime property descriptor)
- skeletons.gui.shared.utils.IItemsRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- skeletons.gui.shared.utils.IRaresCache — DECLARES_METHOD → skeletons.gui.shared.utils.IRaresCache.getAchievementImageUrl (Runtime class dictionary)
- skeletons.gui.shared.utils.IRaresCache — DECLARES_METHOD → skeletons.gui.shared.utils.IRaresCache.getConditions (Runtime class dictionary)
- skeletons.gui.shared.utils.IRaresCache — DECLARES_METHOD → skeletons.gui.shared.utils.IRaresCache.getDescription (Runtime class dictionary)
- skeletons.gui.shared.utils.IRaresCache — DECLARES_METHOD → skeletons.gui.shared.utils.IRaresCache.getHeroInfo (Runtime class dictionary)
- skeletons.gui.shared.utils.IRaresCache — DECLARES_METHOD → skeletons.gui.shared.utils.IRaresCache.getImageData (Runtime class dictionary)
- skeletons.gui.shared.utils.IRaresCache — DECLARES_METHOD → skeletons.gui.shared.utils.IRaresCache.getTitle (Runtime class dictionary)
- skeletons.gui.shared.utils.IRaresCache — DECLARES_METHOD → skeletons.gui.shared.utils.IRaresCache.isLocallyLoaded (Runtime class dictionary)
- skeletons.gui.shared.utils.IRaresCache — DECLARES_METHOD → skeletons.gui.shared.utils.IRaresCache.request (Runtime class dictionary)
- skeletons.gui.shared.utils.IRaresCache — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.shared.utils — IMPORTS → skeletons.gui.shared.utils.requesters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:05Z | runtime_introspection | Read-only REPL inventory: 117 symbols and 117 relationships.
