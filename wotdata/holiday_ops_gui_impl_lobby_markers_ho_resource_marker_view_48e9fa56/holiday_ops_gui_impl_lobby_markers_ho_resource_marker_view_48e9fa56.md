# holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view runtime API

- Module: holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:55:17Z
- Symbols: 140
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "AnimationState", 
    "CONFIG_NAME", 
    "EVENT_BUS_SCOPE", 
    "HOAmberMarkerView", 
    "HOCrystalMarkerView", 
    "HOEmeraldMarkerView", 
    "HOHangarMarkerView", 
    "HOIronMarkerView", 
    "HOObjects", 
    "HOResourceMarkerView", 
    "HoResourceMarkerModel", 
    "HolidayOpsNavigation", 
    "IFriendServiceController", 
    "IItemsCache", 
    "ILobbyContext", 
    "MarkerType", 
    "R", 
    "Resource", 
    "ResourceCollectingConsts", 
    "ResourcesEvent", 
    "SyncDataKeys", 
    "ViewSettings", 
    "absolute_import", 
    "delay", 
    "dependency", 
    "g_eventBus", 
    "getAvgResourcesByCollecting", 
    "getCollectingCooldownTime", 
    "getHOGeneralConfig", 
    "isCollectingAvailable", 
    "serverSettingsChangeListener", 
    "time_utils", 
    "wg_async", 
    "wg_await"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.AnimationState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AVAILABLE", 
    "COLLECTING", 
    "DISABLED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.CONFIG_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOAmberMarkerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "RESOURCE_NAME", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOCrystalMarkerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "RESOURCE_NAME", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOEmeraldMarkerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "RESOURCE_NAME", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView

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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView._HOHangarMarkerView__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView._canShowMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView._setMarkerVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView._updateMarkerVisibility

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOIronMarkerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "RESOURCE_NAME", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOObjects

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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "RESOURCE_NAME", 
    "_HOResourceMarkerView__friendService", 
    "_HOResourceMarkerView__initAnimState", 
    "_HOResourceMarkerView__itemsCache", 
    "_HOResourceMarkerView__lobbyContext", 
    "_HOResourceMarkerView__onBestFriendsUpdated", 
    "_HOResourceMarkerView__onCancelCollectingAnim", 
    "_HOResourceMarkerView__onCollectingAnimStart", 
    "_HOResourceMarkerView__onCollectingAnimationEnd", 
    "_HOResourceMarkerView__onCollectingAnimationStart", 
    "_HOResourceMarkerView__onCollectingUpdateLock", 
    "_HOResourceMarkerView__onDataUpdated", 
    "_HOResourceMarkerView__onFriendHangarEnter", 
    "_HOResourceMarkerView__onFriendHangarExit", 
    "_HOResourceMarkerView__onServerSettingsChanged", 
    "_HOResourceMarkerView__onStartCollectingAvailableAnim", 
    "_HOResourceMarkerView__onSyncCompleted", 
    "_HOResourceMarkerView__updateData", 
    "_HOResourceMarkerView__updateVisibility", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canShowMarkers", 
    "_getEvents", 
    "_onLoading", 
    "_setMarkerVisible", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.markers.ho_hangar_marker_view.HOHangarMarkerView"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__initAnimState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_resource_marker_view.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onBestFriendsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_resource_marker_view.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onCancelCollectingAnim

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_resource_marker_view.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onCollectingAnimStart

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onCollectingAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_resource_marker_view.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onCollectingAnimationStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_resource_marker_view.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onCollectingUpdateLock

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_resource_marker_view.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onDataUpdated

- Kind: method
- Signature: (self, keys, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "keys", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_resource_marker_view.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onFriendHangarEnter

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_resource_marker_view.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onFriendHangarExit

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_resource_marker_view.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onStartCollectingAvailableAnim

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_resource_marker_view.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_resource_marker_view.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_resource_marker_view.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__updateVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_resource_marker_view.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._canShowMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_resource_marker_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_resource_marker_view.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_resource_marker_view.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._setMarkerVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_resource_marker_view.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView"
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getAnimationState", 
    "getCollectAmount", 
    "getIsVisible", 
    "getMarkerType", 
    "getResourceType", 
    "onAnimationEnd", 
    "onAnimationStart", 
    "setAnimationState", 
    "setCollectAmount", 
    "setIsVisible", 
    "setMarkerType", 
    "setResourceType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_resource_marker_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel.getAnimationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_resource_marker_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel.getCollectAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_resource_marker_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel.getIsVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_resource_marker_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel.getMarkerType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_resource_marker_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel.getResourceType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_resource_marker_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel.setAnimationState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_resource_marker_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel.setCollectAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_resource_marker_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel.setIsVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_resource_marker_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel.setMarkerType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_resource_marker_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel.setResourceType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_resource_marker_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_navigationState", 
    "clear", 
    "closeMainViewInProcess", 
    "getCurrentMenuName", 
    "getCurrentObject", 
    "getNavigationState", 
    "onVSEObjectChanged", 
    "setCurrentMenuName", 
    "setObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation.clear

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation.closeMainViewInProcess

- Kind: method
- Signature: (cls, isClose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "isClose"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation.getCurrentMenuName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation.getCurrentObject

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation.getNavigationState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation.setCurrentMenuName

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation.setObject

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController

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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache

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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache"
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache"
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache"
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.MarkerType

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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.Resource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AMBER", 
    "ANYRESOURCE", 
    "CRYSTAL", 
    "EMERALD", 
    "IRON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ResourceCollectingConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "COLLECTINGS", 
    "COLLECTING_ID", 
    "CONFIG_NAME", 
    "COOLDOWN", 
    "FRIEND_RESOURCES", 
    "NOTIFY_NO_FRIENDS_TIMEOUT", 
    "NOTIFY_TIMEOUT", 
    "RESOURCES", 
    "RESOURCES_COLLECTING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ResourcesEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FRIEND_RESOURCE_COLLECTED", 
    "RESOURCE_COLLECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.SyncDataKeys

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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings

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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings", 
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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings"
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings"
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings"
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings"
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings"
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.delay

- Kind: function
- Signature: (timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timeout"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.getAvgResourcesByCollecting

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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.getCollectingCooldownTime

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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.getHOGeneralConfig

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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.isCollectingAvailable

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

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.serverSettingsChangeListener

- Kind: function
- Signature: (*configKeys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3227, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.wg_async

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
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.AnimationState — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOAmberMarkerView — INHERITS → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOCrystalMarkerView — INHERITS → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOEmeraldMarkerView — INHERITS → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView._HOHangarMarkerView__onWindowStatusChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView._canShowMarkers (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView._setMarkerVisible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView._updateMarkerVisibility (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOHangarMarkerView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOIronMarkerView — INHERITS → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOObjects — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__initAnimState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onBestFriendsUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onCancelCollectingAnim (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onCollectingAnimStart (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onCollectingAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onCollectingAnimationStart (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onCollectingUpdateLock (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onFriendHangarEnter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onFriendHangarExit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onStartCollectingAvailableAnim (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__onSyncCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__updateData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._HOResourceMarkerView__updateVisibility (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._canShowMarkers (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView._setMarkerVisible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HOResourceMarkerView — INHERITS → holiday_ops.gui.impl.lobby.markers.ho_hangar_marker_view.HOHangarMarkerView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel.getAnimationState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel.getCollectAmount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel.getIsVisible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel.getMarkerType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel.getResourceType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel.setAnimationState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel.setCollectAmount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel.setIsVisible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel.setMarkerType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel.setResourceType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HoResourceMarkerModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation.closeMainViewInProcess (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation.getCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation.getCurrentObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation.getNavigationState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation.setCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation.setObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.HolidayOpsNavigation — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.getCredentials (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.setCredentials (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ResourceCollectingConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ResourcesEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.Resource — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.SyncDataKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.markers.ho_resource_marker_view — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:55:17Z | runtime_introspection | Read-only REPL inventory: 140 symbols and 132 relationships.
