# gui.Scaleform.daapi.view.lobby.customization.context.context runtime API

- Module: gui.Scaleform.daapi.view.lobby.customization.context.context
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:30:31Z
- Symbols: 340
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.customization.context.context

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "Area", 
    "C11nHangarCameraManager", 
    "CustomMode", 
    "CustomizationContext", 
    "CustomizationModes", 
    "CustomizationTabs", 
    "EditableStyleMode", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IHangarSpace", 
    "IItemsCache", 
    "SeasonType", 
    "SoftException", 
    "StyleDiffsCache", 
    "StyledMode", 
    "VehicleAnchorsUpdater", 
    "_CustomizationEvents", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "adisp_process", 
    "dependency", 
    "first", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_tankActiveCamouflage", 
    "getCommonPurchaseItems", 
    "logging", 
    "nextTick", 
    "partial", 
    "remove3DStyleIncompatibleCommonItems", 
    "removeUncommonItems", 
    "resetC11nItemsNovelty", 
    "typing", 
    "vehicleHasSlot", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.Area

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "MISC", 
    "TANK_PARTS"
  ], 
  "bases": [
    "vehicle_systems.tankStructure.TankPartIndexes"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_C11nHangarCameraManager__getCameraYawPitch", 
    "_C11nHangarCameraManager__getStyleInfoDOFParams", 
    "_C11nHangarCameraManager__rotateTurretAndGun", 
    "_hangarSpace", 
    "_service", 
    "_settingsCore", 
    "currentMode", 
    "enableMovementByMouse", 
    "fini", 
    "init", 
    "isStyleInfo", 
    "locateCameraOnAnchor", 
    "locateCameraOnDecal", 
    "locateCameraToStyleInfoPreview", 
    "resetCustomizationCamera", 
    "vEntity"
  ], 
  "bases": [
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager._C11nHangarCameraManager__getCameraYawPitch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "up", 
      "normal", 
      "clipCos", 
      "maxPitch"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager._C11nHangarCameraManager__getStyleInfoDOFParams

- Kind: method
- Signature: (self, cameraPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraPos"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager._C11nHangarCameraManager__rotateTurretAndGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.currentMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.enableMovementByMouse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enableRotation", 
      "enableZoom"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.isStyleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.locateCameraOnAnchor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "position", 
      "normal", 
      "up", 
      "slotId", 
      "forceRotate", 
      "customConstraints"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.locateCameraOnDecal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "location", 
      "width", 
      "slotId", 
      "relativeSize", 
      "forceRotate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0.5", 
      "False"
    ], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.locateCameraToStyleInfoPreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.resetCustomizationCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "resetRotation", 
      "resetDistance"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.vEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_CustomMode__SELFINSTALL_ITEM_TYPES", 
    "_CustomMode__configureCamouflageComponent", 
    "_CustomMode__configurePersonalNumberComponent", 
    "_CustomMode__configureProjectionDecalComponent", 
    "_CustomMode__configureProjectionDecalComponentMirror", 
    "_CustomMode__configureProjectionDecalComponentProgression", 
    "_CustomMode__configureProjectionDecalComponentScale", 
    "_CustomMode__getBaseComponent", 
    "_applyItems", 
    "_fillOutfits", 
    "_getComponent", 
    "_getRequestData", 
    "_installItem", 
    "_isOutfitsEmpty", 
    "_isOutfitsModified", 
    "_removeItem", 
    "_selectItem", 
    "_selectSlot", 
    "_sellItem", 
    "_unselectItem", 
    "_unselectSlot", 
    "changeCamouflageColor", 
    "changeCamouflageScale", 
    "changeItemProgression", 
    "changeProjectionDecalScale", 
    "enableEditMode", 
    "getNotModifiedItems", 
    "getPurchaseItems", 
    "installItemToAllSeasons", 
    "installItemToAllTankAreas", 
    "isPossibleToInstallItemForAllSeasons", 
    "isPossibleToInstallToAllTankAreas", 
    "mirrorDecal", 
    "previewItem", 
    "removeItemFromAllSeasons", 
    "removeItemFromAllTankAreas", 
    "removeItemPreview", 
    "removeItems", 
    "storedProgressionLevel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configureCamouflageComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configurePersonalNumberComponent

- Kind: method
- Signature: (self, component, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "item"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configureProjectionDecalComponent

- Kind: method
- Signature: (self, component, item, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "component", 
      "item", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configureProjectionDecalComponentMirror

- Kind: method
- Signature: (self, component, item, prevItem, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "component", 
      "item", 
      "prevItem", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configureProjectionDecalComponentProgression

- Kind: method
- Signature: (self, component, item, prevItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "component", 
      "item", 
      "prevItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configureProjectionDecalComponentScale

- Kind: method
- Signature: (self, component, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__getBaseComponent

- Kind: method
- Signature: (self, item, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._applyItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._fillOutfits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._getComponent

- Kind: method
- Signature: (self, item, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._getRequestData

- Kind: method
- Signature: (self, purchaseItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "purchaseItems"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._installItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCD", 
      "slotId", 
      "season", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._isOutfitsEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._isOutfitsModified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._selectItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "progressionLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._selectSlot

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._sellItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._unselectItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._unselectSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.changeCamouflageColor

- Kind: method
- Signature: (self, slotId, paletteIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "paletteIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.changeCamouflageScale

- Kind: method
- Signature: (self, slotId, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.changeItemProgression

- Kind: method
- Signature: (self, slotId, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "progression"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.changeProjectionDecalScale

- Kind: method
- Signature: (self, slotId, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.enableEditMode

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.getNotModifiedItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.getPurchaseItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.installItemToAllSeasons

- Kind: method
- Signature: (self, slotId, slotData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "slotData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.installItemToAllTankAreas

- Kind: method
- Signature: (self, season, slotType, slotData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "season", 
      "slotType", 
      "slotData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.isPossibleToInstallItemForAllSeasons

- Kind: method
- Signature: (self, slotId, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.isPossibleToInstallToAllTankAreas

- Kind: method
- Signature: (self, intCD, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.mirrorDecal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "option"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.previewItem

- Kind: method
- Signature: (self, intCD, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.removeItemFromAllSeasons

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.removeItemFromAllTankAreas

- Kind: method
- Signature: (self, season, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.removeItemPreview

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.removeItems

- Kind: method
- Signature: (self, onlyCurrent, *intCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyCurrent"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.storedProgressionLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "_CustomizationContext__getDefaultStartMode", 
    "_CustomizationContext__getStartMode", 
    "_CustomizationContext__getStartSeason", 
    "_CustomizationContext__onCacheResync", 
    "_CustomizationContext__onOutfitChanged", 
    "_CustomizationContext__onPreviewVehicleChanged", 
    "_CustomizationContext__onVehicleChangeStarted", 
    "_CustomizationContext__onVehicleChanged", 
    "_hangarSpace", 
    "_itemsCache", 
    "_service", 
    "applyItems", 
    "applyingItems", 
    "c11nCameraManager", 
    "canEditStyle", 
    "cancelChanges", 
    "carouselItems", 
    "changeMode", 
    "changeModeWithProgressionDecal", 
    "changeSeason", 
    "commonModifiedOutfit", 
    "commonOriginalOutfit", 
    "editStyle", 
    "events", 
    "fini", 
    "getNotModifedCommonItems", 
    "getPurchaseItems", 
    "hasCommonItems", 
    "init", 
    "isCommonOutfitModified", 
    "isInStyleMode", 
    "isItemsOnAnotherVeh", 
    "isModeChangeInProgress", 
    "isOutfitsModified", 
    "isProgressiveItemsExist", 
    "mode", 
    "modeId", 
    "refreshOutfit", 
    "removeOldSeasonPreview", 
    "resetItemsNovelty", 
    "returnToStyleMode", 
    "season", 
    "selectItem", 
    "selectSlot", 
    "setCarouselItems", 
    "setIsItemsOnAnotherVeh", 
    "setIsProgressiveItemsExist", 
    "styleMode", 
    "stylesDiffsCache", 
    "unselectItem", 
    "unselectSlot", 
    "updateCommonOutfits", 
    "updateOutfits", 
    "vehicle", 
    "vehicleAnchorsUpdater"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__getDefaultStartMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__getStartMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "modeId", 
      "tabId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__getStartSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 777, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__onCacheResync

- Kind: method
- Signature: (self, reason, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "items"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__onOutfitChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__onPreviewVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 752, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__onVehicleChangeStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.applyItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.applyingItems

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.c11nCameraManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.canEditStyle

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.cancelChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.carouselItems

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.changeMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "modeId", 
      "tabId", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.changeModeWithProgressionDecal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemCD", 
      "scrollToItem"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.changeSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.commonModifiedOutfit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.commonOriginalOutfit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.editStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.getNotModifedCommonItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.getPurchaseItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.hasCommonItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "season", 
      "modeId", 
      "tabId", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isCommonOutfitModified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isInStyleMode

- Kind: method
- Signature: (self, styleModeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleModeId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isItemsOnAnotherVeh

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isModeChangeInProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isOutfitsModified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isProgressiveItemsExist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.mode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.modeId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.refreshOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.removeOldSeasonPreview

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.resetItemsNovelty

- Kind: method
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "items"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.returnToStyleMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.season

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.selectItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "progressionLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.selectSlot

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.setCarouselItems

- Kind: method
- Signature: (self, carouselItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "carouselItems"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.setIsItemsOnAnotherVeh

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.setIsProgressiveItemsExist

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.styleMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.stylesDiffsCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.unselectItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.unselectSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.updateCommonOutfits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.updateOutfits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.vehicleAnchorsUpdater

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationModes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "BASE", 
    "BASE_STYLES", 
    "CUSTOM", 
    "STYLES", 
    "STYLE_2D", 
    "STYLE_2D_EDITABLE", 
    "STYLE_3D"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationTabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ALL", 
    "ALWAYS_ENABLED", 
    "ATTACHMENTS", 
    "CAMOUFLAGES", 
    "DEFAULT", 
    "EMBLEMS", 
    "INSCRIPTIONS", 
    "ITEM_TYPES", 
    "MODES", 
    "MODIFICATIONS", 
    "PAINTS", 
    "PROJECTION_DECALS", 
    "REGIONS", 
    "SLOT_TYPES", 
    "STAT_TRACKERS", 
    "STYLES", 
    "STYLES_2D", 
    "STYLES_3D", 
    "TABS_WITH_RARITY", 
    "TAB_NAMES", 
    "TAB_TO_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_EditableStyleMode__getSuitableIntCD", 
    "_EditableStyleMode__installItemToAllAreas", 
    "_EditableStyleMode__processDependentTypes", 
    "_EditableStyleMode__saveDiffs", 
    "_applyItems", 
    "_cancelChanges", 
    "_fillOutfits", 
    "_getAnchorVOs", 
    "_installItem", 
    "_iterOutfitsWithoutItem", 
    "_onStart", 
    "_onStop", 
    "_onVehicleChangeStarted", 
    "_removeItem", 
    "_selectItem", 
    "_selectSlot", 
    "_sellItem", 
    "_settingsCore", 
    "_validateItem", 
    "baseOutfits", 
    "changeCamouflageColor", 
    "changeCamouflageScale", 
    "clearStyle", 
    "getAnchorParams", 
    "getComponentFromSlot", 
    "getDependenciesData", 
    "getItemFromSlot", 
    "getItemInventoryCount", 
    "getPurchaseItems", 
    "getSlotDataFromBaseOutfit", 
    "getSlotDataFromSlot", 
    "getStyleProgressionLevel", 
    "installItemToAllSeasons", 
    "isBaseItem", 
    "isPossibleToInstallItemForAllSeasons", 
    "style"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._EditableStyleMode__getSuitableIntCD

- Kind: method
- Signature: (self, unsuitableItem, dependentByType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unsuitableItem", 
      "dependentByType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._EditableStyleMode__installItemToAllAreas

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._EditableStyleMode__processDependentTypes

- Kind: method
- Signature: (self, selItemTypeID, selItemID, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "selItemTypeID", 
      "selItemID", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._EditableStyleMode__saveDiffs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._applyItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._cancelChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._fillOutfits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._getAnchorVOs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._installItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCD", 
      "slotId", 
      "season", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._iterOutfitsWithoutItem

- Kind: method
- Signature: (self, item, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "count"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._onStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._onStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._onVehicleChangeStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._selectItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "progressionLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._selectSlot

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._sellItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._validateItem

- Kind: method
- Signature: (self, item, slotId, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "slotId", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.baseOutfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.changeCamouflageColor

- Kind: method
- Signature: (self, slotId, paletteIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "paletteIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.changeCamouflageScale

- Kind: method
- Signature: (self, slotId, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.clearStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getAnchorParams

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getComponentFromSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getDependenciesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getItemFromSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getItemInventoryCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "excludeBase"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getPurchaseItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getSlotDataFromBaseOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getSlotDataFromSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getStyleProgressionLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.installItemToAllSeasons

- Kind: method
- Signature: (self, slotId, slotData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "slotData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.isBaseItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.isPossibleToInstallItemForAllSeasons

- Kind: method
- Signature: (self, slotId, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/editable_style_mode.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.style

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "season", 
      "modeId", 
      "tabId", 
      "source", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "areaId", 
      "slotId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfit", 
      "style", 
      "vehCD", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback", 
      "season", 
      "modeId", 
      "tabId", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace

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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.SeasonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.SeasonType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaKind"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_constants.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_StyleDiffsCache__service", 
    "clearDiffs", 
    "clearModeDiffs", 
    "fini", 
    "getDiff", 
    "getDiffs", 
    "saveDiff", 
    "saveDiffs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.clearDiffs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_diffs_cache.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.clearModeDiffs

- Kind: method
- Signature: (self, is3D)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "is3D"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_diffs_cache.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_diffs_cache.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.getDiff

- Kind: method
- Signature: (self, style, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "style", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_diffs_cache.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.getDiffs

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "style"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_diffs_cache.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.saveDiff

- Kind: method
- Signature: (self, style, season, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "style", 
      "season", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_diffs_cache.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.saveDiffs

- Kind: method
- Signature: (self, style, diffs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "style", 
      "diffs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_diffs_cache.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "STYLE_SLOT", 
    "_applyItems", 
    "_cancelChanges", 
    "_fillOutfits", 
    "_getAnchorVOs", 
    "_getAppliedItems", 
    "_getRequestData", 
    "_installItem", 
    "_isOutfitsEmpty", 
    "_isOutfitsModified", 
    "_onStart", 
    "_onVehicleChangeStarted", 
    "_removeItem", 
    "_selectItem", 
    "_sellItem", 
    "_settingsCore", 
    "changeAutoRent", 
    "changeStyleProgressionLevel", 
    "clearStyle", 
    "getDependenciesData", 
    "getPurchaseItems", 
    "getStyleInfo", 
    "getStyleProgressionLevel", 
    "isAutoRentEnabled", 
    "modifiedStyle", 
    "originalStyle", 
    "prolongRent", 
    "removeStyle"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._applyItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._cancelChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._fillOutfits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._getAnchorVOs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._getAppliedItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOriginal"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._getRequestData

- Kind: method
- Signature: (self, purchaseItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "purchaseItems"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._installItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCD", 
      "slotId", 
      "season", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._isOutfitsEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._isOutfitsModified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._onStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._onVehicleChangeStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "season"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._selectItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "progressionLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._sellItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.changeAutoRent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.changeStyleProgressionLevel

- Kind: method
- Signature: (self, toLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.clearStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.getDependenciesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.getPurchaseItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.getStyleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.getStyleProgressionLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.isAutoRentEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.modifiedStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.originalStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.prolongRent

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "style"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.removeStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "refresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "_VehicleAnchorsUpdater__changeAnchorsStates", 
    "_VehicleAnchorsUpdater__delAllAnchors", 
    "_VehicleAnchorsUpdater__hangarSpace", 
    "_VehicleAnchorsUpdater__onAnchorHovered", 
    "_VehicleAnchorsUpdater__onAnchorUnhovered", 
    "_VehicleAnchorsUpdater__onCarouselItemSelected", 
    "_VehicleAnchorsUpdater__onCarouselItemUnselected", 
    "_VehicleAnchorsUpdater__onChangesCanceled", 
    "_VehicleAnchorsUpdater__onInterfaceScaleChanged", 
    "_VehicleAnchorsUpdater__onItemInstalled", 
    "_VehicleAnchorsUpdater__onItemsRemoved", 
    "_VehicleAnchorsUpdater__onPropertySheetHidden", 
    "_VehicleAnchorsUpdater__onPropertySheetShown", 
    "_VehicleAnchorsUpdater__onSeasonChanged", 
    "_VehicleAnchorsUpdater__onVehicleChangeStarted", 
    "_VehicleAnchorsUpdater__onVehicleChanged", 
    "_VehicleAnchorsUpdater__onVehicleLoadFinished", 
    "_VehicleAnchorsUpdater__onVehicleLoadStarted", 
    "_VehicleAnchorsUpdater__resetCollisions", 
    "_VehicleAnchorsUpdater__service", 
    "_VehicleAnchorsUpdater__setCollisions", 
    "_VehicleAnchorsUpdater__settingsCore", 
    "_VehicleAnchorsUpdater__spreadAnchorsApart", 
    "_VehicleAnchorsUpdater__subscribeToAppearanceChange", 
    "_VehicleAnchorsUpdater__unsubscribeFromAppearanceChange", 
    "_VehicleAnchorsUpdater__updateAnchorsState", 
    "_VehicleAnchorsUpdater__updateAnchorsVisability", 
    "_VehicleAnchorsUpdater__updateAttachmentAnchorsVisability", 
    "_VehicleAnchorsUpdater__updateDecalAnchorsVisability", 
    "_VehicleAnchorsUpdater__updateProjectionDecalAnchorsVisability", 
    "_VehicleAnchorsUpdater__updateRegionsAnchorsVisability", 
    "attachMenuToAnchor", 
    "changeAnchorParams", 
    "displayLine", 
    "displayMenu", 
    "getAnchorState", 
    "getProcessedAnchor", 
    "hideAllAnchors", 
    "onAnchorStateChanged", 
    "onCameraLocated", 
    "registerInscriptionController", 
    "setAnchorShift", 
    "setAnchors", 
    "setMainView", 
    "setMenuParams", 
    "startUpdater", 
    "stopUpdater", 
    "updateAnchorPositionAndNormal"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__changeAnchorsStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__delAllAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onAnchorHovered

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onAnchorUnhovered

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onCarouselItemSelected

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onCarouselItemUnselected

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onChangesCanceled

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onInterfaceScaleChanged

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onItemInstalled

- Kind: method
- Signature: (self, item, slotId, season, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "item", 
      "slotId", 
      "season", 
      "component"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onItemsRemoved

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onPropertySheetHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onPropertySheetShown

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onSeasonChanged

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleChangeStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleLoadFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleLoadStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__resetCollisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__setCollisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__spreadAnchorsApart

- Kind: method
- Signature: (self, visibleAnchors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visibleAnchors"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__subscribeToAppearanceChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__unsubscribeFromAppearanceChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateAnchorsState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateAnchorsVisability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateAttachmentAnchorsVisability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateDecalAnchorsVisability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateProjectionDecalAnchorsVisability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateRegionsAnchorsVisability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.attachMenuToAnchor

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.changeAnchorParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "slotId", 
      "isDisplayed", 
      "isAutoScalable", 
      "isCollidable", 
      "isActive"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.displayLine

- Kind: method
- Signature: (self, display)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "display"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.displayMenu

- Kind: method
- Signature: (self, display)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "display"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.getAnchorState

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.getProcessedAnchor

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.hideAllAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.onAnchorStateChanged

- Kind: method
- Signature: (self, uid, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.onCameraLocated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "locatedSlotId"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.registerInscriptionController

- Kind: method
- Signature: (self, inscriptionController, inputLines)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "inscriptionController", 
      "inputLines"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.setAnchorShift

- Kind: method
- Signature: (self, slotId, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "shift"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.setAnchors

- Kind: method
- Signature: (self, displayObjects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "displayObjects"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.setMainView

- Kind: method
- Signature: (self, displayObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "displayObject"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.setMenuParams

- Kind: method
- Signature: (self, menuDisplayObject, menuWidth, menuHeight, menuCenterX, menuCenterY)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "menuDisplayObject", 
      "menuWidth", 
      "menuHeight", 
      "menuCenterX", 
      "menuCenterY"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.startUpdater

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.stopUpdater

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.updateAnchorPositionAndNormal

- Kind: method
- Signature: (self, slotId, position, normal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "position", 
      "normal"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/vehicle_anchors_updater.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context._CustomizationEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "fini"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context._CustomizationEvents.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context._CustomizationEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/context.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context._logger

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

### gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_adisp_process__hideWaiting", 
    "_adisp_process__nextWaiting", 
    "_adisp_process__stepCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process._adisp_process__hideWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process._adisp_process__nextWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process._adisp_process__stepCallback

- Kind: method
- Signature: (self, isStop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isStop"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.g_currentVehicle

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

### gui.Scaleform.daapi.view.lobby.customization.context.context.g_tankActiveCamouflage

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_vehTypeDescrToSeason", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.active_vehicle.ActiveVehicleSeasonType"
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.getCommonPurchaseItems

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.remove3DStyleIncompatibleCommonItems

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "outfit", 
      "style", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/shared.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.removeUncommonItems

- Kind: function
- Signature: (outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/shared.py", 
    "first_line": 1336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.resetC11nItemsNovelty

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "items"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/shared.py", 
    "first_line": 970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.vehicleHasSlot

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "slotType", 
      "vehicle", 
      "modelsSet"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/shared.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.context.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.customization.context.context.Area — INHERITS → vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager._C11nHangarCameraManager__getCameraYawPitch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager._C11nHangarCameraManager__getStyleInfoDOFParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager._C11nHangarCameraManager__rotateTurretAndGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.enableMovementByMouse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.isStyleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.locateCameraOnAnchor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.locateCameraOnDecal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.locateCameraToStyleInfoPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.resetCustomizationCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.currentMode (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager.vEntity (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.C11nHangarCameraManager — INHERITS → helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configureCamouflageComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configurePersonalNumberComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configureProjectionDecalComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configureProjectionDecalComponentMirror (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configureProjectionDecalComponentProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__configureProjectionDecalComponentScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._CustomMode__getBaseComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._fillOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._getComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._getRequestData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._installItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._isOutfitsEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._isOutfitsModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._selectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._unselectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode._unselectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.changeCamouflageColor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.changeCamouflageScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.changeItemProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.changeProjectionDecalScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.enableEditMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.getNotModifiedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.getPurchaseItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.installItemToAllSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.installItemToAllTankAreas (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.isPossibleToInstallItemForAllSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.isPossibleToInstallToAllTankAreas (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.mirrorDecal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.previewItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.removeItemFromAllSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.removeItemFromAllTankAreas (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.removeItemPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.removeItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode.storedProgressionLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomMode — INHERITS → gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__getDefaultStartMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__getStartMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__getStartSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__onOutfitChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__onPreviewVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext._CustomizationContext__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.canEditStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.cancelChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.changeMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.changeModeWithProgressionDecal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.changeSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.editStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.getNotModifedCommonItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.getPurchaseItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.hasCommonItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isCommonOutfitModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isInStyleMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isOutfitsModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.refreshOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.removeOldSeasonPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.resetItemsNovelty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.returnToStyleMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.selectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.setCarouselItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.setIsItemsOnAnotherVeh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.setIsProgressiveItemsExist (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.unselectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.unselectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.updateCommonOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.updateOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.applyingItems (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.c11nCameraManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.carouselItems (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.commonModifiedOutfit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.commonOriginalOutfit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.events (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isItemsOnAnotherVeh (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isModeChangeInProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.isProgressiveItemsExist (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.mode (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.modeId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.season (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.styleMode (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.stylesDiffsCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.vehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext.vehicleAnchorsUpdater (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationModes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.CustomizationTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._EditableStyleMode__getSuitableIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._EditableStyleMode__installItemToAllAreas (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._EditableStyleMode__processDependentTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._EditableStyleMode__saveDiffs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._cancelChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._fillOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._getAnchorVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._installItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._iterOutfitsWithoutItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._onStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._onStop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._selectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode._validateItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.changeCamouflageColor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.changeCamouflageScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.clearStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getComponentFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getDependenciesData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getItemFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getItemInventoryCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getPurchaseItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getSlotDataFromBaseOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getSlotDataFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.getStyleProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.installItemToAllSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.isBaseItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.isPossibleToInstallItemForAllSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.baseOutfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode.style (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.EditableStyleMode — INHERITS → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.inited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.space (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.spaceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.spacePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.SeasonType — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.clearDiffs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.clearModeDiffs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.getDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.getDiffs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.saveDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache.saveDiffs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyleDiffsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._cancelChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._fillOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._getAnchorVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._getAppliedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._getRequestData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._installItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._isOutfitsEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._isOutfitsModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._onStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode._sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.changeAutoRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.changeStyleProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.clearStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.getDependenciesData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.getPurchaseItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.getStyleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.getStyleProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.isAutoRentEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.prolongRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.removeStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.modifiedStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode.originalStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.context.StyledMode — INHERITS → gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__changeAnchorsStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__delAllAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onAnchorHovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onAnchorUnhovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onCarouselItemSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onCarouselItemUnselected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onChangesCanceled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onInterfaceScaleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onItemInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onItemsRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onPropertySheetHidden (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onPropertySheetShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onSeasonChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleLoadFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__onVehicleLoadStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__resetCollisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__setCollisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__spreadAnchorsApart (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__subscribeToAppearanceChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__unsubscribeFromAppearanceChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateAnchorsState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateAnchorsVisability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateAttachmentAnchorsVisability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateDecalAnchorsVisability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateProjectionDecalAnchorsVisability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater._VehicleAnchorsUpdater__updateRegionsAnchorsVisability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.attachMenuToAnchor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.changeAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.displayLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.displayMenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.getAnchorState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.getProcessedAnchor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.hideAllAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.onAnchorStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.onCameraLocated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.registerInscriptionController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.setAnchorShift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.setAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.setMainView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.setMenuParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.startUpdater (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.stopUpdater (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater.updateAnchorPositionAndNormal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.VehicleAnchorsUpdater — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context._CustomizationEvents — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context._CustomizationEvents.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context._CustomizationEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process._adisp_process__hideWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process._adisp_process__nextWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process._adisp_process__stepCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.context.adisp_process — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.context — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.context.context — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.context.context — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.context.context — EXPOSES_RUNTIME_INSTANCE → gui.active_vehicle.ActiveVehicleSeasonType (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.context.context — IMPORTS → Event (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.context — IMPORTS → adisp (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.context — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.context — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.context — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:30:31Z | runtime_introspection | Read-only REPL inventory: 340 symbols and 336 relationships.
