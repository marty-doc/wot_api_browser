# gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:32:14Z
- Symbols: 62
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "IMapboxController", 
    "MapboxPrimeTimeView", 
    "MapboxServerPresenter", 
    "PREBATTLE_ACTION_NAME", 
    "PrimeTimeStatus", 
    "R", 
    "RankedPrimeTimeMeta", 
    "ServerListItemPresenter", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "text_styles", 
    "time_formatters", 
    "time_utils"
  ]
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.addProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.forceUpdateProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.getUnseenItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.handleSurveyCompleted

- Kind: method
- Signature: (self, surveyData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "surveyData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.isMapboxMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.isMapboxPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.removeProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.selectMapboxBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "numBattles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.showMapboxInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.showSurvey

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.surveyManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_MapboxPrimeTimeView__getStatusTitle", 
    "_MapboxPrimeTimeView__getTimeText", 
    "_MapboxPrimeTimeView__mapboxCtrl", 
    "_getActualServers", 
    "_getController", 
    "_getPrbActionName", 
    "_getPrbForcedActionName", 
    "_getServerText", 
    "_populate", 
    "_prepareData", 
    "_serverPresenterClass", 
    "_setBackground", 
    "_setHeaderData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RankedPrimeTimeMeta.RankedPrimeTimeMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._MapboxPrimeTimeView__getStatusTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/mapbox/mapbox_prime_time_view.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._MapboxPrimeTimeView__getTimeText

- Kind: method
- Signature: (self, serverInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/mapbox/mapbox_prime_time_view.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._getActualServers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/mapbox/mapbox_prime_time_view.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/mapbox/mapbox_prime_time_view.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._getPrbActionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/mapbox/mapbox_prime_time_view.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._getPrbForcedActionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/mapbox/mapbox_prime_time_view.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._getServerText

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "serverList", 
      "serverInfo", 
      "isServerNameShort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/mapbox/mapbox_prime_time_view.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/mapbox/mapbox_prime_time_view.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._prepareData

- Kind: method
- Signature: (self, serverList, serverInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "serverList", 
      "serverInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/mapbox/mapbox_prime_time_view.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._setBackground

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/mapbox/mapbox_prime_time_view.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._setHeaderData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/mapbox/mapbox_prime_time_view.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxServerPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildTooltip", 
    "isEnabled"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter"
  ]
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxServerPresenter._buildTooltip

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxServerPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/mapbox/mapbox_prime_time_view.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxServerPresenter.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxServerPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/mapbox/mapbox_prime_time_view.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.RankedPrimeTimeMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setBackgroundSourceS", 
    "as_setHeaderDataS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase"
  ]
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.RankedPrimeTimeMeta.as_setBackgroundSourceS

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.RankedPrimeTimeMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/RankedPrimeTimeMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.RankedPrimeTimeMeta.as_setHeaderDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.RankedPrimeTimeMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/RankedPrimeTimeMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_RES_ROOT", 
    "_ServerListItemPresenter__getPrimeTimeStatus", 
    "_ServerListItemPresenter__invalidatePrimeTimeStatus", 
    "_buildTooltip", 
    "_compare", 
    "_getIsAvailable", 
    "asDict", 
    "deltaFormatter", 
    "getName", 
    "getPeripheryID", 
    "getPingStatus", 
    "getPingValue", 
    "getShortName", 
    "getTimeLeft", 
    "invalidatePingData", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "statusDeltaFormatter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter._ServerListItemPresenter__getPrimeTimeStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter._ServerListItemPresenter__invalidatePrimeTimeStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter._buildTooltip

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter._getIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.deltaFormatter

- Kind: method
- Signature: (cls, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.getPeripheryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.getPingStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.getPingValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.getShortName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.invalidatePingData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.statusDeltaFormatter

- Kind: method
- Signature: (cls, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prime_time_view_base.py", 
    "first_line": 83, 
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

- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.showSurvey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController.surveyManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.IMapboxController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._MapboxPrimeTimeView__getStatusTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._MapboxPrimeTimeView__getTimeText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._getActualServers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._getController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._getPrbActionName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._getPrbForcedActionName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._getServerText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._prepareData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._setBackground (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView._setHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxPrimeTimeView — INHERITS → gui.Scaleform.daapi.view.meta.RankedPrimeTimeMeta.RankedPrimeTimeMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxServerPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxServerPresenter._buildTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxServerPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxServerPresenter.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.MapboxServerPresenter — INHERITS → gui.Scaleform.daapi.view.lobby.prime_time_view_base.ServerListItemPresenter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.RankedPrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.RankedPrimeTimeMeta.as_setBackgroundSourceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.RankedPrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.RankedPrimeTimeMeta.as_setHeaderDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.RankedPrimeTimeMeta — INHERITS → gui.Scaleform.daapi.view.lobby.prime_time_view_base.PrimeTimeViewBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter._ServerListItemPresenter__getPrimeTimeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter._ServerListItemPresenter__invalidatePrimeTimeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter._buildTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter._getIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.asDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.deltaFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.getName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.getPeripheryID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.getPingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.getPingValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.getShortName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.getTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.invalidatePingData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter.statusDeltaFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view.ServerListItemPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view — IMPORTS → gui.shared.formatters.time_formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.mapbox.mapbox_prime_time_view — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:32:14Z | runtime_introspection | Read-only REPL inventory: 62 symbols and 67 relationships.
