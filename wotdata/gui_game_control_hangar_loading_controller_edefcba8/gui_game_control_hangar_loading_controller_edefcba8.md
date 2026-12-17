# gui.game_control.hangar_loading_controller runtime API

- Module: gui.game_control.hangar_loading_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:32Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### gui.game_control.hangar_loading_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Event", 
    "HangarLoadingController", 
    "IGoodiesCache", 
    "IHangarLoadingController", 
    "IHangarSpace", 
    "IItemsCache", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.game_control.hangar_loading_controller.HangarLoadingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_HangarLoadingController__goodiesCache", 
    "_HangarLoadingController__hangarLoadedAfterLoginNotify", 
    "_HangarLoadingController__hangarSpace", 
    "_HangarLoadingController__itemsCache", 
    "fini", 
    "isHangarLoadedAfterLogin", 
    "onAccountBecomeNonPlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited"
  ], 
  "bases": [
    "skeletons.gui.game_control.IHangarLoadingController"
  ]
}

### gui.game_control.hangar_loading_controller.HangarLoadingController._HangarLoadingController__hangarLoadedAfterLoginNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.HangarLoadingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_loading_controller.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.HangarLoadingController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.HangarLoadingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_loading_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.HangarLoadingController.isHangarLoadedAfterLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.HangarLoadingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_loading_controller.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.HangarLoadingController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.HangarLoadingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_loading_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.HangarLoadingController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.HangarLoadingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_loading_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.HangarLoadingController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.HangarLoadingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_loading_controller.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.HangarLoadingController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.HangarLoadingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_loading_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.HangarLoadingController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.HangarLoadingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/hangar_loading_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.game_control.hangar_loading_controller.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "demountKitID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IGoodiesCache", 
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
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "discoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IGoodiesCache", 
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
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mentoringLicenseID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IGoodiesCache", 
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
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "recertificationFormID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IGoodiesCache", 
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
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.IHangarLoadingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isHangarLoadedAfterLogin", 
    "onHangarLoadedAfterLogin"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.hangar_loading_controller.IHangarLoadingController.isHangarLoadedAfterLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarLoadingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.IHangarSpace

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

### gui.game_control.hangar_loading_controller.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace", 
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

### gui.game_control.hangar_loading_controller.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace", 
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

### gui.game_control.hangar_loading_controller.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace", 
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

### gui.game_control.hangar_loading_controller.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace", 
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

### gui.game_control.hangar_loading_controller.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace", 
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

### gui.game_control.hangar_loading_controller.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace", 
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

### gui.game_control.hangar_loading_controller.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace"
}

### gui.game_control.hangar_loading_controller.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace"
}

### gui.game_control.hangar_loading_controller.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace"
}

### gui.game_control.hangar_loading_controller.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace"
}

### gui.game_control.hangar_loading_controller.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace"
}

### gui.game_control.hangar_loading_controller.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace", 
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

### gui.game_control.hangar_loading_controller.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace", 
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

### gui.game_control.hangar_loading_controller.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace", 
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

### gui.game_control.hangar_loading_controller.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace", 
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

### gui.game_control.hangar_loading_controller.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace", 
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

### gui.game_control.hangar_loading_controller.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace", 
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

### gui.game_control.hangar_loading_controller.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace"
}

### gui.game_control.hangar_loading_controller.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace"
}

### gui.game_control.hangar_loading_controller.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace"
}

### gui.game_control.hangar_loading_controller.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace", 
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

### gui.game_control.hangar_loading_controller.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace"
}

### gui.game_control.hangar_loading_controller.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace", 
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

### gui.game_control.hangar_loading_controller.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace", 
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

### gui.game_control.hangar_loading_controller.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace", 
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

### gui.game_control.hangar_loading_controller.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace", 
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

### gui.game_control.hangar_loading_controller.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace", 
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

### gui.game_control.hangar_loading_controller.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace", 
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

### gui.game_control.hangar_loading_controller.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace", 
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

### gui.game_control.hangar_loading_controller.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace"
}

### gui.game_control.hangar_loading_controller.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_loading_controller.IHangarSpace"
}

### gui.game_control.hangar_loading_controller.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.game_control.hangar_loading_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_loading_controller.IItemsCache"
}

### gui.game_control.hangar_loading_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_loading_controller.IItemsCache"
}

### gui.game_control.hangar_loading_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hangar_loading_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.hangar_loading_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hangar_loading_controller.IItemsCache"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.hangar_loading_controller.HangarLoadingController — DECLARES_METHOD → gui.game_control.hangar_loading_controller.HangarLoadingController._HangarLoadingController__hangarLoadedAfterLoginNotify (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.HangarLoadingController — DECLARES_METHOD → gui.game_control.hangar_loading_controller.HangarLoadingController.fini (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.HangarLoadingController — DECLARES_METHOD → gui.game_control.hangar_loading_controller.HangarLoadingController.isHangarLoadedAfterLogin (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.HangarLoadingController — DECLARES_METHOD → gui.game_control.hangar_loading_controller.HangarLoadingController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.HangarLoadingController — DECLARES_METHOD → gui.game_control.hangar_loading_controller.HangarLoadingController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.HangarLoadingController — DECLARES_METHOD → gui.game_control.hangar_loading_controller.HangarLoadingController.onConnected (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.HangarLoadingController — DECLARES_METHOD → gui.game_control.hangar_loading_controller.HangarLoadingController.onDisconnected (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.HangarLoadingController — DECLARES_METHOD → gui.game_control.hangar_loading_controller.HangarLoadingController.onLobbyInited (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.HangarLoadingController — INHERITS → skeletons.gui.game_control.IHangarLoadingController (Runtime class __bases__)
- gui.game_control.hangar_loading_controller.IGoodiesCache — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IGoodiesCache.clear (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IGoodiesCache — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IGoodiesCache.fini (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IGoodiesCache — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IGoodiesCache — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IGoodiesCache — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IGoodiesCache — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IGoodiesCache — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IGoodiesCache — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IGoodiesCache — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IGoodiesCache — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IGoodiesCache — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IGoodiesCache — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IGoodiesCache — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IGoodiesCache — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IGoodiesCache.init (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.game_control.hangar_loading_controller.IHangarLoadingController — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IHangarLoadingController.isHangarLoadedAfterLogin (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IHangarLoadingController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IHangarSpace.destroy (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IHangarSpace.init (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_loading_controller.IHangarSpace.inited (Runtime property descriptor)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_loading_controller.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_loading_controller.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_loading_controller.IHangarSpace.isPremium (Runtime property descriptor)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_loading_controller.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_loading_controller.IHangarSpace.space (Runtime property descriptor)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_loading_controller.IHangarSpace.spaceID (Runtime property descriptor)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_loading_controller.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_loading_controller.IHangarSpace.spacePath (Runtime property descriptor)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_loading_controller.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.game_control.hangar_loading_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.hangar_loading_controller.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.game_control.hangar_loading_controller.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.hangar_loading_controller.IItemsCache — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IItemsCache — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IItemsCache — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IItemsCache — DECLARES_METHOD → gui.game_control.hangar_loading_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.hangar_loading_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.hangar_loading_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.hangar_loading_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.hangar_loading_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.hangar_loading_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.hangar_loading_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.hangar_loading_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.hangar_loading_controller — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.hangar_loading_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:32Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 68 relationships.
