# skeletons.gui.shared.utils runtime API

- Module: skeletons.gui.shared.utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:31Z
- Symbols: 117
- Resources: 0

## Runtime symbols

### skeletons.gui.shared.utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "attribute_count": 5, 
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
  "attribute_count": 47, 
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
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 4, 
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
  "owner_class": "skeletons.gui.shared.utils.IHangarSpaceReloader", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "spaceName", 
      "visibilityMask", 
      "waitingMessage", 
      "backgroundImage", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IHangarSpaceReloader.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IHangarSpaceReloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.shared.utils.IHangarSpaceReloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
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
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getBadgeByID

- Kind: method
- Signature: (self, badgeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "badgeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getBadges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getBattleRoyaleStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "arenaType", 
      "databaseID", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getClanInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getCrewSkin

- Kind: method
- Signature: (self, skinID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skinID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getDismissedTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getDogTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getInventoryTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "limit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getInventoryTankmenRO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getItem

- Kind: method
- Signature: (self, itemTypeID, nationID, innationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "nationID", 
      "innationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getItemByCD

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "criteria", 
      "nationID", 
      "onlyWithPrices", 
      "limit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getItemsAsync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "criteria", 
      "nationID", 
      "onlyWithPrices", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getLayout

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getLayoutState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getLayoutsVehicleCopy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "ignoreDisabledProgression"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getPreviousItem

- Kind: method
- Signature: (self, itemTypeID, invDataIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "invDataIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getReceivedBadges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlySelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getServiceRecordCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getStockVehicle

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getTankman

- Kind: method
- Signature: (self, tmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tmanInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getTankmanDossier

- Kind: method
- Signature: (self, tmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tmanInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemType, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getVehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getVehicle

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getVehicleCopy

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getVehicleCopyByCD

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getVehicleDossiersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.getWTR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.invalidateCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "allTankmen", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.requestUserDossier

- Kind: method
- Signature: (self, databaseID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "databaseID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IItemsRequester.requestUserVehicleDossier

- Kind: method
- Signature: (self, databaseID, vehTypeCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "databaseID", 
      "vehTypeCompDescr", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "skeletons.gui.shared.utils.IItemsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "databaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 10, 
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
  "owner_class": "skeletons.gui.shared.utils.IRaresCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "imgType", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IRaresCache.getConditions

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IRaresCache.getDescription

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IRaresCache.getHeroInfo

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IRaresCache.getImageData

- Kind: method
- Signature: (self, imgType, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "imgType", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IRaresCache.getTitle

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IRaresCache.isLocallyLoaded

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achieveID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.shared.utils.IRaresCache.request

- Kind: method
- Signature: (self, listOfIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.utils.IRaresCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listOfIds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T13:12:31Z | runtime_introspection | Read-only REPL inventory: 117 symbols and 117 relationships.
