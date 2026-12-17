# holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view runtime API

- Module: holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:55:14Z
- Symbols: 149
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "HOCustomizationObjectMarkerView", 
    "HOFairMarkerView", 
    "HOFirMarkerView", 
    "HOHangarMarkerView", 
    "HOInstallationMarkerView", 
    "HOObjects", 
    "HoCustomizationObjectMarkerModel", 
    "IFriendServiceController", 
    "IHolidayOpsController", 
    "ISettingsCore", 
    "MarkerObjects", 
    "MarkerType", 
    "R", 
    "SyncDataKeys", 
    "ViewSettings", 
    "absolute_import", 
    "dependency"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_HOCustomizationObjectMarkerView__isMaxLevelState", 
    "_HOCustomizationObjectMarkerView__onLevelUpdate", 
    "_OBJECT_TYPE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_friendService", 
    "_getEvents", 
    "_hoController", 
    "_onDataUpdated", 
    "_onLoading", 
    "_onObjectUpdate", 
    "_setMarkerVisible", 
    "_settingsCore", 
    "_updateMarker", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.markers.ho_hangar_marker_view.HOHangarMarkerView"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView._HOCustomizationObjectMarkerView__isMaxLevelState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_customization_object_marker_view.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView._HOCustomizationObjectMarkerView__onLevelUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_customization_object_marker_view.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_customization_object_marker_view.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView._onDataUpdated

- Kind: method
- Signature: (self, keys, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "keys", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_customization_object_marker_view.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_customization_object_marker_view.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView._onObjectUpdate

- Kind: method
- Signature: (self, objectName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_customization_object_marker_view.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView._setMarkerVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_customization_object_marker_view.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView._updateMarker

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_customization_object_marker_view.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOFairMarkerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OBJECT_TYPE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOFirMarkerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OBJECT_TYPE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_HOHangarMarkerView__ACTIVE_WINDOW_STATUSES", 
    "_HOHangarMarkerView__ALIASES_WITHOUT_MARKERS", 
    "_HOHangarMarkerView__LAYERS_WITHOUT_MARKERS", 
    "_HOHangarMarkerView__STATES_WITHOUT_MARKERS", 
    "_HOHangarMarkerView__guiLoader", 
    "_HOHangarMarkerView__onWindowStatusChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canShowMarkers", 
    "_finalize", 
    "_hoController", 
    "_onLoading", 
    "_setMarkerVisible", 
    "_settingsCore", 
    "_updateMarkerVisibility"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView._HOHangarMarkerView__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_hangar_marker_view.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView._canShowMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_hangar_marker_view.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_hangar_marker_view.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_hangar_marker_view.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView._setMarkerVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_hangar_marker_view.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView._updateMarkerVisibility

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_hangar_marker_view.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOInstallationMarkerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_OBJECT_TYPE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_GROUP", 
    "CHALLENGE", 
    "FIELD_KITCHEN", 
    "GIFT_MACHINE", 
    "GIFT_MACHINE_SIDE", 
    "MARKETPLACE", 
    "RESOURCES", 
    "SACK_OWNER", 
    "SCULPTURE", 
    "TOWN", 
    "TREE", 
    "UPGRADABLE_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "MAX_LEVEL", 
    "_initialize", 
    "getCurrentLevel", 
    "getIsAbleForUpgrade", 
    "getIsCameraOnUnderSpace", 
    "getIsMaxLevelState", 
    "getIsVisible", 
    "getMarkerType", 
    "getObjectType", 
    "onLevelUpdate", 
    "setCurrentLevel", 
    "setIsAbleForUpgrade", 
    "setIsCameraOnUnderSpace", 
    "setIsMaxLevelState", 
    "setIsVisible", 
    "setMarkerType", 
    "setObjectType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_customization_object_marker_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_customization_object_marker_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.getIsAbleForUpgrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_customization_object_marker_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.getIsCameraOnUnderSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_customization_object_marker_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.getIsMaxLevelState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_customization_object_marker_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.getIsVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_customization_object_marker_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.getMarkerType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_customization_object_marker_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.getObjectType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_customization_object_marker_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.setCurrentLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_customization_object_marker_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.setIsAbleForUpgrade

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_customization_object_marker_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.setIsCameraOnUnderSpace

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_customization_object_marker_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.setIsMaxLevelState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_customization_object_marker_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.setIsVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_customization_object_marker_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.setMarkerType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_customization_object_marker_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.setObjectType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_customization_object_marker_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "choiceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "initialResourceID", 
      "receivedResourceID", 
      "initialValue", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "toyID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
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

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTriggered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "menuName", 
      "tabName", 
      "isReset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.MarkerObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FAIR", 
    "FIR", 
    "INSTALLATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.MarkerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT", 
    "FRIEND", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.SyncDataKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "COMPLETED_GUEST_QUESTS", 
    "FRIEND_SLOTS", 
    "HANGAR_NAME_MASK", 
    "INVENTORY_TOYS", 
    "LEVEL", 
    "OBJECTS_LEVELS", 
    "PIGGY_BANK_ACTIVE_ITEM_INDEX", 
    "POINTS", 
    "PREV_HO_LEVEL", 
    "RESOURCE_COLLECTING", 
    "SELECTED_DISCOUNTS", 
    "SLOTS", 
    "STROKE_COUNT", 
    "TOY_COLLECTION", 
    "VEHICLE_BONUS_CHOICES", 
    "XP_BONUS_CHOICE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings"
}

### holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView._HOCustomizationObjectMarkerView__isMaxLevelState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView._HOCustomizationObjectMarkerView__onLevelUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView._onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView._onObjectUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView._setMarkerVisible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView._updateMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView — INHERITS → holiday_ops.gui.impl.lobby.markers.ho_hangar_marker_view.HOHangarMarkerView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOFairMarkerView — INHERITS → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOFirMarkerView — INHERITS → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView._HOHangarMarkerView__onWindowStatusChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView._canShowMarkers (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView._setMarkerVisible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView._updateMarkerVisibility (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOHangarMarkerView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOInstallationMarkerView — INHERITS → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOCustomizationObjectMarkerView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HOObjects — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.getCurrentLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.getIsAbleForUpgrade (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.getIsCameraOnUnderSpace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.getIsMaxLevelState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.getIsVisible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.getMarkerType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.getObjectType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.setCurrentLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.setIsAbleForUpgrade (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.setIsCameraOnUnderSpace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.setIsMaxLevelState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.setIsVisible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.setMarkerType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel.setObjectType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.HoCustomizationObjectMarkerModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.applySetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.applySettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.applyStorages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.clearStorages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.getSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.packSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.previewSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.revertSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.isReady (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.options (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore.storages (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.MarkerObjects — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.SyncDataKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_customization_object_marker_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:55:14Z | runtime_introspection | Read-only REPL inventory: 149 symbols and 149 relationships.
