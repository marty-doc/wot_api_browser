# advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view runtime API

- Module: advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:12Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BaseMarkerView", 
    "HOHangarMarkerStatesObserver", 
    "IFriendServiceController", 
    "MarkerView", 
    "absolute_import", 
    "dependency", 
    "isHolidayOpsActive"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_adventController", 
    "_getAvailableDoorsToOpenAmount", 
    "_getEvents", 
    "_isAnimationEnabled", 
    "_isVisible", 
    "_updateMarker", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.common.hangar_marker_view.HangarMarkerView"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView._getAvailableDoorsToOpenAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/markers/marker_view.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/markers/marker_view.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView._isAnimationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/markers/marker_view.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView._isVisible

- Kind: method
- Signature: (self, doorsToOpenAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "doorsToOpenAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/markers/marker_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView._updateMarker

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/markers/marker_view.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView"
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.HOHangarMarkerStatesObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "currentState", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.HOHangarMarkerStatesObserver.currentState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.HOHangarMarkerStatesObserver"
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.HOHangarMarkerStatesObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.HOHangarMarkerStatesObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_hangar_marker_view.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.HOHangarMarkerStatesObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.HOHangarMarkerStatesObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_hangar_marker_view.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.HOHangarMarkerStatesObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.HOHangarMarkerStatesObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_hangar_marker_view.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController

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

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController"
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController"
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController"
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController"
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController"
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController"
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController"
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController", 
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

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.MarkerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_MarkerView__friendService", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createStatesObserver", 
    "_getEvents", 
    "_isAnimationEnabled", 
    "_isVisible"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.MarkerView._createStatesObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.MarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/markers/marker_view.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.MarkerView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.MarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/markers/marker_view.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.MarkerView._isAnimationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.MarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/markers/marker_view.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.MarkerView._isVisible

- Kind: method
- Signature: (self, doorsToOpenAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.MarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "doorsToOpenAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/markers/marker_view.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.isHolidayOpsActive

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView._getAvailableDoorsToOpenAmount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView._isAnimationEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView._isVisible (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView._updateMarker (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.BaseMarkerView — INHERITS → gui.impl.lobby.common.hangar_marker_view.HangarMarkerView (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.HOHangarMarkerStatesObserver — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.HOHangarMarkerStatesObserver.isObservingState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.HOHangarMarkerStatesObserver — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.HOHangarMarkerStatesObserver.onEnterState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.HOHangarMarkerStatesObserver — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.HOHangarMarkerStatesObserver.onExitState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.HOHangarMarkerStatesObserver — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.HOHangarMarkerStatesObserver.currentState (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.HOHangarMarkerStatesObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.addBestFriend (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.getFriendName (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.getFriendState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.updateFriendList (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.bestFriendList (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.friendList (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.MarkerView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.MarkerView._createStatesObserver (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.MarkerView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.MarkerView._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.MarkerView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.MarkerView._isAnimationEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.MarkerView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.MarkerView._isVisible (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view.MarkerView — INHERITS → advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.markers.marker_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:12Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 39 relationships.
