# advent_calendar.gui.impl.lobby.feature.markers.marker_view runtime API

- Module: advent_calendar.gui.impl.lobby.feature.markers.marker_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:55Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### advent_calendar.gui.impl.lobby.feature.markers.marker_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DoorState", 
    "HangarMarkerView", 
    "IAdventCalendarController", 
    "MarkerView", 
    "MarkerViewModel", 
    "R", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "getDoorState"
  ]
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.DoorState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CLOSED", 
    "EXPIRED", 
    "OPENED", 
    "READY_TO_OPEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_HangarMarkerView__ACTIVE_WINDOW_STATUSES", 
    "_HangarMarkerView__ALIASES_WITHOUT_MARKERS", 
    "_HangarMarkerView__LAYERS_WITHOUT_MARKERS", 
    "_HangarMarkerView__UPDATING_WINDOW_STATUSES", 
    "_HangarMarkerView__guiLoader", 
    "_HangarMarkerView__onWindowStatusChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canShowMarkers", 
    "_createStatesObserver", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_setMarkerVisible", 
    "_updateMarker", 
    "_updateMarkerVisibility", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._HangarMarkerView__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/hangar_marker_view.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._canShowMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/hangar_marker_view.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._createStatesObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/hangar_marker_view.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/hangar_marker_view.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/hangar_marker_view.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/hangar_marker_view.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._setMarkerVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/hangar_marker_view.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._updateMarker

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/hangar_marker_view.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._updateMarkerVisibility

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/hangar_marker_view.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView"
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "awaitDoorOpenQuestCompletion", 
    "completedAwardsQuests", 
    "config", 
    "getAdventCalendarGroupedQuestsRewards", 
    "getCurrentDayNumber", 
    "getCurrentTime", 
    "getDoorOpenQuestName", 
    "getDoorOpenTimeUI", 
    "getDoorOpenTokenName", 
    "getQuestByDayId", 
    "getRewardsLootBox", 
    "isActive", 
    "isAvailable", 
    "isAvailableAndActivePhase", 
    "isAvailableAndPostActivePhase", 
    "isDoorOpened", 
    "isEnabled", 
    "isFirstEventDay", 
    "isInActivePhase", 
    "isInPostActivePhase", 
    "lootBoxesTooltipConfig", 
    "onConfigChanged", 
    "onDoorOpened", 
    "onDoorsStateChanged", 
    "onLootBoxesConfigChanged", 
    "postEventEndDate", 
    "postEventStartDate", 
    "progressionQuestMayBeCompleted", 
    "progressionRewardQuestsOrdered", 
    "startDate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Kind: method
- Signature: (self, dayID, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dayID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.completedAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getCurrentDayNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getCurrentTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getDoorOpenQuestName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "day"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getDoorOpenTimeUI

- Kind: method
- Signature: (self, doorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "doorId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getDoorOpenTokenName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "day"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getQuestByDayId

- Kind: method
- Signature: (self, dayId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dayId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getRewardsLootBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isAvailableAndActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isAvailableAndPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isDoorOpened

- Kind: method
- Signature: (self, dayID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dayID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isFirstEventDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isInActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isInPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.lootBoxesTooltipConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.postEventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.postEventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.progressionQuestMayBeCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "openedDoorsAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.progressionRewardQuestsOrdered

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.startDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView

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

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView._getAvailableDoorsToOpenAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView", 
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

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView", 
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

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView._isAnimationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView", 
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

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView._isVisible

- Kind: method
- Signature: (self, doorsToOpenAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView", 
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

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView._updateMarker

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView", 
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

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView"
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getAvailableDoorsAmount", 
    "getIsAnimationEnabled", 
    "getIsPostEvent", 
    "getIsVisible", 
    "setAvailableDoorsAmount", 
    "setIsAnimationEnabled", 
    "setIsPostEvent", 
    "setIsVisible"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/marker_view_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.getAvailableDoorsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/marker_view_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.getIsAnimationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/marker_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.getIsPostEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/marker_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.getIsVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/marker_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.setAvailableDoorsAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/marker_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.setIsAnimationEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/marker_view_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.setIsPostEvent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/marker_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.setIsVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/gen/view_models/views/lobby/marker_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings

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

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings", 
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

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings"
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings"
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings"
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings"
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings"
}

### advent_calendar.gui.impl.lobby.feature.markers.marker_view.getDoorState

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

- advent_calendar.gui.impl.lobby.feature.markers.marker_view.DoorState — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._HangarMarkerView__onWindowStatusChanged (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._canShowMarkers (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._createStatesObserver (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._finalize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._getEvents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._setMarkerVisible (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._updateMarker (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView._updateMarkerVisibility (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView.viewModel (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.HangarMarkerView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.IAdventCalendarController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.getAvailableDoorsAmount (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.getIsAnimationEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.getIsPostEvent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.getIsVisible (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.setAvailableDoorsAmount (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.setIsAnimationEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.setIsPostEvent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel.setIsVisible (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView._getAvailableDoorsToOpenAmount (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView._getEvents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView._isAnimationEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView._isVisible (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView._updateMarker (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView.viewModel (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.MarkerView — INHERITS → gui.impl.lobby.common.hangar_marker_view.HangarMarkerView (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.clear (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.flags (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.layoutID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.model (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.proxy (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.markers.marker_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:55Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 64 relationships.
