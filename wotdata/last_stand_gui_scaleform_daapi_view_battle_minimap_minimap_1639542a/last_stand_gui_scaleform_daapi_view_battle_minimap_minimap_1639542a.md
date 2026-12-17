# last_stand.gui.scaleform.daapi.view.battle.minimap.minimap runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.minimap.minimap
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:55Z
- Symbols: 245
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "AreaMarkerEntry", 
    "AreaStaticMarkerPlugin", 
    "ArenaVehiclesPlugin", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BATTLE_CTRL_ID", 
    "BaseAreaMarkerEntriesPlugin", 
    "BattleReplay", 
    "CenteredPersonalEntriesPlugin", 
    "ClassicTeleportPlugin", 
    "EquipmentsPlugin", 
    "GUI", 
    "INVALID_TARGET_ID", 
    "IS_DEVELOPMENT", 
    "LSAreaMarkerEntriesPlugin", 
    "LSAreaStaticMarkerPlugin", 
    "LSArenaPhasesComponent", 
    "LSEquipmentsPlugin", 
    "LSMarkerComponentNames", 
    "LSMinimapComponent", 
    "LSMinimapMeta", 
    "LSMinimapPingPlugin", 
    "LSMinimapScaleMixin", 
    "LSMinimapVehiclesPlugin", 
    "LSPersonalEntriesPlugin", 
    "LSTeleportPlugin", 
    "LS_ROLE_PREFIX", 
    "MINIMAP_SCALE_TYPES", 
    "MarkerType", 
    "Math", 
    "MinimapEntry", 
    "MinimapPingPlugin", 
    "ReplyState", 
    "SimplePlugin", 
    "StaticDeathZoneVisual", 
    "_BASE_PING_RANGE", 
    "_C_NAME", 
    "_LOCATION_PING_RANGE", 
    "absolute_import", 
    "avatar_getter", 
    "division", 
    "findFirst", 
    "findMarkerEntity", 
    "getVehicleRole", 
    "makeCallbackWeak", 
    "makeMousePositionToEpicWorldPosition", 
    "nextTick", 
    "settings", 
    "viewvalues"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getBCMarkerType", 
    "getIsReplied", 
    "getTargetID", 
    "hasAnimation", 
    "setHasAnimation", 
    "setIsReplied"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.getBCMarkerType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.getIsReplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.getTargetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.hasAnimation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.setHasAnimation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.setIsReplied

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_AreaStaticMarkerPlugin__addStaticMarker", 
    "_AreaStaticMarkerPlugin__calculateMarkerScale", 
    "_AreaStaticMarkerPlugin__checkMarkers", 
    "_AreaStaticMarkerPlugin__delStaticMarker", 
    "_onReplyFeedbackReceived", 
    "applyNewSize", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__addStaticMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "areaID", 
      "creatorID", 
      "position", 
      "locationMarkerSubtype", 
      "markerText", 
      "numberOfReplies", 
      "isTargetForPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "0", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__calculateMarkerScale

- Kind: method
- Signature: (self, minimapSizeIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "minimapSizeIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__checkMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__delStaticMarker

- Kind: method
- Signature: (self, objectID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin._onReplyFeedbackReceived

- Kind: method
- Signature: (self, ucmdID, replierID, markerType, oldReplyCount, newReplyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "ucmdID", 
      "replierID", 
      "markerType", 
      "oldReplyCount", 
      "newReplyCount"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin.applyNewSize

- Kind: method
- Signature: (self, sizeIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sizeIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "_ArenaVehiclesPlugin__addEntryToPool", 
    "_ArenaVehiclesPlugin__aoiEstimateRadius", 
    "_ArenaVehiclesPlugin__aoiToFarCallbacksIDs", 
    "_ArenaVehiclesPlugin__canShowVehicleHp", 
    "_ArenaVehiclesPlugin__clearAoIToFarCallback", 
    "_ArenaVehiclesPlugin__clearDestroyCallback", 
    "_ArenaVehiclesPlugin__destroyCallbacksIDs", 
    "_ArenaVehiclesPlugin__destroyDuration", 
    "_ArenaVehiclesPlugin__flagHpMinimap", 
    "_ArenaVehiclesPlugin__flags", 
    "_ArenaVehiclesPlugin__getSpottedAnimation", 
    "_ArenaVehiclesPlugin__handleAoIToFarCallback", 
    "_ArenaVehiclesPlugin__handleDestroyCallback", 
    "_ArenaVehiclesPlugin__handleShowExtendedInfo", 
    "_ArenaVehiclesPlugin__isDestroyImmediately", 
    "_ArenaVehiclesPlugin__isObserver", 
    "_ArenaVehiclesPlugin__isSPG", 
    "_ArenaVehiclesPlugin__onMinimapVehicleAdded", 
    "_ArenaVehiclesPlugin__onMinimapVehicleRemoved", 
    "_ArenaVehiclesPlugin__onTeamChanged", 
    "_ArenaVehiclesPlugin__playSpottedSound", 
    "_ArenaVehiclesPlugin__playerVehicleID", 
    "_ArenaVehiclesPlugin__replayRegistrator", 
    "_ArenaVehiclesPlugin__setActive", 
    "_ArenaVehiclesPlugin__setAlive", 
    "_ArenaVehiclesPlugin__setAoIToFarCallback", 
    "_ArenaVehiclesPlugin__setDestroyCallback", 
    "_ArenaVehiclesPlugin__setDestroyed", 
    "_ArenaVehiclesPlugin__setGUILabel", 
    "_ArenaVehiclesPlugin__setLocationAndMatrix", 
    "_ArenaVehiclesPlugin__showDestroyEntries", 
    "_ArenaVehiclesPlugin__showFeatures", 
    "_ArenaVehiclesPlugin__showMinimapHP", 
    "_ArenaVehiclesPlugin__showVehicleHp", 
    "_ArenaVehiclesPlugin__switchToVehicle", 
    "_ArenaVehiclesPlugin__tempHealthStorage", 
    "_convertSettingToFeatures", 
    "_getDisplayedName", 
    "_getDisplayedVehicleClassTag", 
    "_getGuiPropsName", 
    "_getIsObserver", 
    "_getPlayerVehicleID", 
    "_getSymbolName", 
    "_hideVehicle", 
    "_notifyVehicleAdded", 
    "_notifyVehicleRemoved", 
    "_onMinimapFeedbackReceived", 
    "_onVehicleFeedbackReceived", 
    "_onVehicleHealthChanged", 
    "_setInAoI", 
    "_setVehicleInfo", 
    "_showVehicle", 
    "_skipMarker", 
    "addVehicleInfo", 
    "getVehiclePosition", 
    "invalidateArenaInfo", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "setSettings", 
    "setShowMinimapHP", 
    "start", 
    "stop", 
    "updateControlMode", 
    "updatePositions", 
    "updateSettings", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin", 
    "gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__addEntryToPool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "location", 
      "positions"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearAoIToFarCallback

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearDestroyCallback

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__getSpottedAnimation

- Kind: method
- Signature: (self, entry, isSpotted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entry", 
      "isSpotted"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleAoIToFarCallback

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleDestroyCallback

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleShowExtendedInfo

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleAdded

- Kind: method
- Signature: (self, vProxy, vInfo, guiProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vProxy", 
      "vInfo", 
      "guiProps"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleRemoved

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onTeamChanged

- Kind: method
- Signature: (self, teamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teamID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__playSpottedSound

- Kind: method
- Signature: (entry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "entry"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setActive

- Kind: method
- Signature: (self, entry, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entry", 
      "active"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAlive

- Kind: method
- Signature: (self, vehicleID, entry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "entry"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAoIToFarCallback

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyCallback

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyed

- Kind: method
- Signature: (self, vehicleID, entry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "entry"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setGUILabel

- Kind: method
- Signature: (self, entry, guiLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entry", 
      "guiLabel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setLocationAndMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entry", 
      "location", 
      "matrix"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showFeatures

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showMinimapHP

- Kind: method
- Signature: (self, showHp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showHp"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showVehicleHp

- Kind: method
- Signature: (self, vehicleId, entryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleId", 
      "entryId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__switchToVehicle

- Kind: method
- Signature: (self, prevCtrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prevCtrlID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._convertSettingToFeatures

- Kind: method
- Signature: (self, value, previous, settingsType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "value", 
      "previous", 
      "settingsType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getDisplayedName

- Kind: method
- Signature: (self, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getDisplayedVehicleClassTag

- Kind: method
- Signature: (self, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getGuiPropsName

- Kind: method
- Signature: (self, guiProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guiProps"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getIsObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getPlayerVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getSymbolName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._hideVehicle

- Kind: method
- Signature: (self, entry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entry"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._notifyVehicleAdded

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._notifyVehicleRemoved

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._onMinimapFeedbackReceived

- Kind: method
- Signature: (self, eventID, entityID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "entityID", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "vehicleID", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._onVehicleHealthChanged

- Kind: method
- Signature: (self, vehicleID, currH, maxH)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "currH", 
      "maxH"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._setInAoI

- Kind: method
- Signature: (self, entry, isInAoI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entry", 
      "isInAoI"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._setVehicleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "entry", 
      "vInfo", 
      "guiProps", 
      "isSpotted"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._showVehicle

- Kind: method
- Signature: (self, vehicleID, location)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "location"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._skipMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vInfo", 
      "vProxy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "arenaDP"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.getVehiclePosition

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "flags", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "flags", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1016, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 938, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.setSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.setShowMinimapHP

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 912, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.updateControlMode

- Kind: method
- Signature: (self, mode, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.updatePositions

- Kind: method
- Signature: (self, iterator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iterator"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1049, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.updateSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BATTLE_CHAT_COMMAND_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "AFFIRMATIVE", 
    "ATTACKING_BASE", 
    "ATTACKING_ENEMY", 
    "ATTACKING_ENEMY_WITH_SPG", 
    "ATTACKING_OBJECTIVE", 
    "ATTACK_BASE", 
    "ATTACK_ENEMY", 
    "ATTACK_OBJECTIVE", 
    "ATTENTION_TO_POSITION", 
    "CANCEL_REPLY", 
    "CLEAR_CHAT_COMMANDS", 
    "COMMENDATION", 
    "CONFIRM", 
    "DEFENDING_BASE", 
    "DEFENDING_OBJECTIVE", 
    "DEFEND_BASE", 
    "DEFEND_OBJECTIVE", 
    "EPIC_GLOBAL_CENTER", 
    "EPIC_GLOBAL_EAST", 
    "EPIC_GLOBAL_HQ_ATK", 
    "EPIC_GLOBAL_HQ_DEF", 
    "EPIC_GLOBAL_SAVE_TANKS_ATK", 
    "EPIC_GLOBAL_SAVE_TANKS_DEF", 
    "EPIC_GLOBAL_TIME_ATK", 
    "EPIC_GLOBAL_TIME_DEF", 
    "EPIC_GLOBAL_WEST", 
    "EVENT_CHAT_1", 
    "EVENT_CHAT_1_EX", 
    "EVENT_CHAT_2", 
    "EVENT_CHAT_2_EX", 
    "EVENT_CHAT_3", 
    "EVENT_CHAT_3_EX", 
    "EVENT_CHAT_4", 
    "EVENT_CHAT_4_EX", 
    "EVENT_CHAT_5", 
    "EVENT_CHAT_5_EX", 
    "EVENT_CHAT_6", 
    "EVENT_CHAT_6_EX", 
    "EVENT_CHAT_7", 
    "EVENT_CHAT_7_EX", 
    "FLAG_POINT", 
    "GOING_THERE", 
    "HELPME", 
    "MOVE_TO_TARGET_POINT", 
    "MOVING_TO_TARGET_POINT", 
    "NAVIGATION_POINT", 
    "NEGATIVE", 
    "OVERHEATEDGUN", 
    "POSITIVE", 
    "PREBATTLE_WAYPOINT", 
    "RELOADINGGUN", 
    "RELOADING_CASSETE", 
    "RELOADING_READY", 
    "RELOADING_READY_CASSETE", 
    "RELOADING_UNAVAILABLE", 
    "REPLY", 
    "SHOOTING_POINT", 
    "SOS", 
    "SPG_AIM_AREA", 
    "SUPPORTING_ALLY", 
    "THANKS", 
    "TURNBACK", 
    "VEHICLE_SPOTPOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "createMarker", 
    "deleteMarker", 
    "invoke", 
    "setActive", 
    "setMatrix", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.createMarker

- Kind: method
- Signature: (self, uniqueID, symbol, container, matrix, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "symbol", 
      "container", 
      "matrix", 
      "active"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.deleteMarker

- Kind: method
- Signature: (self, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.invoke

- Kind: method
- Signature: (self, uniqueID, name, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "name"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.setActive

- Kind: method
- Signature: (self, uniqueID, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.setMatrix

- Kind: method
- Signature: (self, uniqueID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CenteredPersonalEntriesPlugin__centerMapBasedOnMode", 
    "_CenteredPersonalEntriesPlugin__mode", 
    "_CenteredPersonalEntriesPlugin__savedEntry", 
    "_getPostmortemCenterEntry", 
    "initControlMode", 
    "updateControlMode"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin._CenteredPersonalEntriesPlugin__centerMapBasedOnMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin._getPostmortemCenterEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin.initControlMode

- Kind: method
- Signature: (self, mode, available)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "available"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin.updateControlMode

- Kind: method
- Signature: (self, mode, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ClassicTeleportPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onMinimapClicked"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ClassicTeleportPlugin.onMinimapClicked

- Kind: method
- Signature: (self, x, y, buttonIdx, minimapScaleIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ClassicTeleportPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "buttonIdx", 
      "minimapScaleIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/minimap.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EquipmentsPlugin__generator", 
    "_EquipmentsPlugin__onEquipmentMarkerShown", 
    "_getSymbolFromMarker", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin._EquipmentsPlugin__onEquipmentMarkerShown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "equipment", 
      "position", 
      "_", 
      "interval", 
      "team"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin._getSymbolFromMarker

- Kind: method
- Signature: (self, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "marker"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.INVALID_TARGET_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_LSAreaMarkerEntriesPlugin__checkReplayFeedback", 
    "_LSAreaMarkerEntriesPlugin__onReplyFeedbackReceived", 
    "_addEntryEx", 
    "_getMarkerFromTargetID", 
    "createMarker", 
    "setEntryParameters", 
    "setHasAnimation", 
    "start", 
    "stop"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin", 
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin._LSAreaMarkerEntriesPlugin__checkReplayFeedback

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "markerType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin._LSAreaMarkerEntriesPlugin__onReplyFeedbackReceived

- Kind: method
- Signature: (self, targetID, replierID, markerType, oldReplyCount, newReplyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "targetID", 
      "replierID", 
      "markerType", 
      "oldReplyCount", 
      "newReplyCount"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin._addEntryEx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "symbol", 
      "container", 
      "matrix", 
      "active", 
      "targetID", 
      "bcMarkerType", 
      "transformProps"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False", 
      "-1", 
      "<default:chat_commands_consts.MarkerType>", 
      "<default:__builtin__.long>"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin._getMarkerFromTargetID

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "markerType"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin.createMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "symbol", 
      "container", 
      "matrix", 
      "active", 
      "targetID", 
      "bcMarkerType"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "-1", 
      "<default:chat_commands_consts.MarkerType>"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin.setEntryParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "doClip", 
      "scaleType"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "2"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin.setHasAnimation

- Kind: method
- Signature: (self, componentID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaStaticMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_addEntry"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.AreaStaticMarkerPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaStaticMarkerPlugin._addEntry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaStaticMarkerPlugin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "symbol", 
      "container", 
      "matrix", 
      "active", 
      "transformProps"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False", 
      "<default:__builtin__.long>"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onBattleLoading", 
    "_setupEnvironment", 
    "cleanBCMarkers", 
    "getInstance", 
    "hideVehicleOnMinimap", 
    "isLastPhase", 
    "onCleanBCMarkersRequested", 
    "onDestroy", 
    "onHideVehicleOnMinimap", 
    "onPhaseChanged", 
    "onPhaseTimeChanged", 
    "set_activeEnvironment", 
    "set_activePhase", 
    "set_isBCMarkersCleanupEnabled", 
    "set_timeLeft"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent._onBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent._setupEnvironment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInstant"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.cleanBCMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.getInstance

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.hideVehicleOnMinimap

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.isLastPhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.set_activeEnvironment

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.set_activePhase

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.set_timeLeft

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSEquipmentsPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LS_EQ_MARKER_TO_SYMBOL", 
    "_SYMBOL_DEATH_ZONE", 
    "_getSymbolFromMarker"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin", 
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.EquipmentsPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSEquipmentsPlugin._getSymbolFromMarker

- Kind: method
- Signature: (self, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSEquipmentsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "marker"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMarkerComponentNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "CAMP", 
    "MAGNUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_DEFAULT_ARENA_SIZE", 
    "_MINIMAP_1M_IN_PX", 
    "_SZ_MARGIN", 
    "_createFlashComponent", 
    "_dispose", 
    "_getSafeZoneScale", 
    "_onShowDeathZone", 
    "_populate", 
    "_processMinimapSize", 
    "_setupPlugins", 
    "changeMinimapZoom", 
    "getVisualBounds", 
    "setEntryParameters", 
    "setMinimapCenterEntry"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._createFlashComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._getSafeZoneScale

- Kind: method
- Signature: (self, dzVisual)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dzVisual"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._onShowDeathZone

- Kind: method
- Signature: (self, dzVisual)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dzVisual"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._processMinimapSize

- Kind: method
- Signature: (self, minSize, maxSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "minSize", 
      "maxSize"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent.changeMinimapZoom

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent.getVisualBounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent.setEntryParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entryId", 
      "doClip", 
      "scaleType"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "2"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent.setMinimapCenterEntry

- Kind: method
- Signature: (self, entryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entryID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setMapDimensionsS", 
    "as_setZoomModeS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapMeta.as_setMapDimensionsS

- Kind: method
- Signature: (self, widthPx, heightPx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "widthPx", 
      "heightPx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/LSMinimapMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapMeta.as_setZoomModeS

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/LSMinimapMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getClickPosition", 
    "_getIdByBaseNumber", 
    "_getNearestMarkerEntity", 
    "_make3DPingEntity", 
    "_processCommandByPosition"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin", 
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.MinimapPingPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin._getClickPosition

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "y"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin._getIdByBaseNumber

- Kind: method
- Signature: (self, team, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "team", 
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin._getNearestMarkerEntity

- Kind: method
- Signature: (self, inPosition, pingRange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "inPosition", 
      "pingRange"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin._make3DPingEntity

- Kind: method
- Signature: (self, commands, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "commands", 
      "entity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin._processCommandByPosition

- Kind: method
- Signature: (self, commands, locationCommand, position, minimapScaleIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "commands", 
      "locationCommand", 
      "position", 
      "minimapScaleIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "REAL_SCALE_CONTAINERS", 
    "_addEntry"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin._addEntry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "symbol", 
      "container", 
      "matrix", 
      "active", 
      "transformProps"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False", 
      "<default:__builtin__.long>"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDisplayedVehicleClassTag", 
    "_onHideVehicleOnMinimap", 
    "lsBattleGuiCtrl", 
    "start", 
    "stop"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin", 
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.ArenaVehiclesPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin._getDisplayedVehicleClassTag

- Kind: method
- Signature: (self, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin._onHideVehicleOnMinimap

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin.lsBattleGuiCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SYMBOL", 
    "_onShowDeathZone", 
    "_setMinimapCenter", 
    "initControlMode", 
    "start", 
    "stop", 
    "updateControlMode"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin", 
    "gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin._onShowDeathZone

- Kind: method
- Signature: (self, dzVisual)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dzVisual"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin._setMinimapCenter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin.initControlMode

- Kind: method
- Signature: (self, mode, available)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "available"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin.updateControlMode

- Kind: method
- Signature: (self, mode, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSTeleportPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getClickPosition"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.minimap.ClassicTeleportPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSTeleportPlugin._getClickPosition

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSTeleportPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "y"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/minimap.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LS_ROLE_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MINIMAP_SCALE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ADAPTED_SCALE", 
    "NATIVE", 
    "NO_SCALE", 
    "PROPORTIONAL", 
    "REAL_SCALE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MarkerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MarkerType.getEnumValueByName

- Kind: method
- Signature: (markerTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MarkerType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "markerTypeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_commands_consts.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_entryID", 
    "_isActive", 
    "_matrix", 
    "clear", 
    "getID", 
    "getMatrix", 
    "isActive", 
    "setActive", 
    "setMatrix"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/entries.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/entries.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.getMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/entries.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/entries.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.setActive

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "active"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/entries.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.setMatrix

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/entries.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_MinimapPingPlugin__handleKeyDownEvent", 
    "_MinimapPingPlugin__handleKeyUpEvent", 
    "_MinimapPingPlugin__haveHintsLeft", 
    "_getClickPosition", 
    "_getIdByBaseNumber", 
    "_getNearestLocationIDForPosition", 
    "_make3DGoingToPing", 
    "_make3DPingBases", 
    "_make3DSPGAimArea", 
    "_processCommandByPosition", 
    "_processReplyCommand", 
    "_replyPing3DMarker", 
    "_setupKeyBindingEvents", 
    "_specialMinimapCommand", 
    "getHintSection", 
    "onMinimapClicked", 
    "sessionProvider", 
    "start", 
    "stop", 
    "updateControlMode"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.SimpleMinimapPingPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._MinimapPingPlugin__handleKeyDownEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._MinimapPingPlugin__handleKeyUpEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._MinimapPingPlugin__haveHintsLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._getClickPosition

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "y"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._getIdByBaseNumber

- Kind: method
- Signature: (self, team, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "team", 
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1807, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._getNearestLocationIDForPosition

- Kind: method
- Signature: (position, pRange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "position", 
      "pRange"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._make3DGoingToPing

- Kind: method
- Signature: (self, x, y, mapScaleIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "mapScaleIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._make3DPingBases

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "commands", 
      "bases", 
      "baseName"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1810, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._make3DSPGAimArea

- Kind: method
- Signature: (self, x, y, mapScaleIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "mapScaleIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._processCommandByPosition

- Kind: method
- Signature: (self, commands, locationCommand, position, minimapScaleIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "commands", 
      "locationCommand", 
      "position", 
      "minimapScaleIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._processReplyCommand

- Kind: method
- Signature: (self, replyState, commands, uniqueId, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "replyState", 
      "commands", 
      "uniqueId", 
      "commandKey"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._replyPing3DMarker

- Kind: method
- Signature: (self, commands, uniqueId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "commands", 
      "uniqueId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._setupKeyBindingEvents

- Kind: method
- Signature: (self, isSPGAndStrategicView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSPGAndStrategicView"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._specialMinimapCommand

- Kind: method
- Signature: (self, x, y, mapScaleIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "mapScaleIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin.getHintSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin.onMinimapClicked

- Kind: method
- Signature: (self, x, y, buttonIdx, minimapScaleIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "buttonIdx", 
      "minimapScaleIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin.updateControlMode

- Kind: method
- Signature: (self, mode, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ReplyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CAN_CANCEL_REPLY", 
    "CAN_CONFIRM", 
    "CAN_REPLY", 
    "CAN_RESPOND", 
    "NO_REPLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_addEntry", 
    "_arenaDP", 
    "_arenaVisitor", 
    "_ctrlMode", 
    "_ctrlVehicleID", 
    "_delEntry", 
    "_invoke", 
    "_isInArcadeMode", 
    "_isInArtyMode", 
    "_isInFreeCamMode", 
    "_isInPostmortemMode", 
    "_isInRespawnDeath", 
    "_isInStrategicMode", 
    "_isInVideoMode", 
    "_isVehicleSelection", 
    "_move", 
    "_playSound2D", 
    "_setActive", 
    "_setMatrix", 
    "applyNewSize", 
    "fini", 
    "init", 
    "initControlMode", 
    "onMinimapClicked", 
    "sessionProvider", 
    "setSettings", 
    "settingsCore", 
    "updateControlMode", 
    "updateSettings"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._addEntry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "symbol", 
      "container", 
      "matrix", 
      "active", 
      "transformProps"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "<default:__builtin__.long>"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._delEntry

- Kind: method
- Signature: (self, entryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._invoke

- Kind: method
- Signature: (self, entryID, name, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entryID", 
      "name"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInArcadeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInArtyMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInFreeCamMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInPostmortemMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInRespawnDeath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInStrategicMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInVideoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isVehicleSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._move

- Kind: method
- Signature: (self, entryID, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entryID", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._playSound2D

- Kind: method
- Signature: (self, soundID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._setActive

- Kind: method
- Signature: (self, entryID, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entryID", 
      "active"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._setMatrix

- Kind: method
- Signature: (self, entryID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entryID", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.applyNewSize

- Kind: method
- Signature: (self, sizeIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sizeIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.init

- Kind: method
- Signature: (self, arenaVisitor, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaVisitor", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.initControlMode

- Kind: method
- Signature: (self, mode, available)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "available"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.onMinimapClicked

- Kind: method
- Signature: (self, x, y, buttonIdx, minimapScaleIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "buttonIdx", 
      "minimapScaleIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.setSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.updateControlMode

- Kind: method
- Signature: (self, mode, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.updateSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_StaticDeathZoneVisual__getCurrentColor", 
    "_StaticDeathZoneVisual__onSettingsChanged", 
    "_drawBorders", 
    "_hideBorders", 
    "_onArenaBorderTypeChanged", 
    "_onAvatarReady", 
    "_onEntityActiveChanged", 
    "_removeBorders", 
    "_spaceID", 
    "_updateBorderDrawType", 
    "getClosestPoint", 
    "getClosestPointInverted", 
    "getDimensions", 
    "getPolygon", 
    "hide", 
    "onDestroy", 
    "onHideDeathZone", 
    "onShowDeathZone", 
    "resize", 
    "sessionProvider", 
    "settingsCore", 
    "show"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._StaticDeathZoneVisual__getCurrentColor

- Kind: method
- Signature: (self, colorBlind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "colorBlind"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._StaticDeathZoneVisual__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._drawBorders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._hideBorders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._onArenaBorderTypeChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._onEntityActiveChanged

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._removeBorders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._updateBorderDrawType

- Kind: method
- Signature: (self, arenaDrawType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDrawType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.getClosestPoint

- Kind: method
- Signature: (self, point, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "point", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.getClosestPointInverted

- Kind: method
- Signature: (self, point, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "point", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.getDimensions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.getPolygon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.resize

- Kind: method
- Signature: (self, position, size, rotation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "size", 
      "rotation"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZoneVisual.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap._BASE_PING_RANGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap._C_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALIVE_VEHICLES", 
    "DEAD_VEHICLES", 
    "EQUIPMENTS", 
    "FLAGS", 
    "HQS", 
    "ICONS", 
    "PERSONAL", 
    "PROTECTION_ZONE", 
    "TEAM_POINTS", 
    "ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap._LOCATION_PING_RANGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.findMarkerEntity

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/utils/__init__.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.getVehicleRole

- Kind: function
- Signature: (vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/ls_vehicle_role_helper.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callback"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/stricted_loading.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.makeMousePositionToEpicWorldPosition

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "clickedX", 
      "clickedY", 
      "bounds", 
      "hitArea"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "210"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.nextTick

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

### last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.viewvalues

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

- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.getBCMarkerType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.getIsReplied (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.getTargetID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.hasAnimation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.setHasAnimation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry.setIsReplied (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaMarkerEntry — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__addStaticMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__calculateMarkerScale (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__checkMarkers (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__delStaticMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin._onReplyFeedbackReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin.applyNewSize (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.AreaStaticMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__addEntryToPool (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearAoIToFarCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearDestroyCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__getSpottedAnimation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleAoIToFarCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleDestroyCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleShowExtendedInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleAdded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleRemoved (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onTeamChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__playSpottedSound (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setActive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAlive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAoIToFarCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyed (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setGUILabel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setLocationAndMatrix (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showFeatures (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showMinimapHP (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showVehicleHp (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__switchToVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._convertSettingToFeatures (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getDisplayedName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getDisplayedVehicleClassTag (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getGuiPropsName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getIsObserver (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getPlayerVehicleID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._getSymbolName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._hideVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._notifyVehicleAdded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._notifyVehicleRemoved (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._onMinimapFeedbackReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._onVehicleFeedbackReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._onVehicleHealthChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._setInAoI (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._setVehicleInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._showVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin._skipMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.addVehicleInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.getVehiclePosition (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.invalidateArenaInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.invalidatePlayerStatus (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.invalidateVehicleStatus (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.invalidateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.setSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.setShowMinimapHP (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.updateControlMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.updatePositions (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.updateSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin.updateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ArenaVehiclesPlugin — INHERITS → gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BATTLE_CHAT_COMMAND_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.createMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.deleteMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.invoke (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.setActive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.setMatrix (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin.update (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.BaseAreaMarkerEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin._CenteredPersonalEntriesPlugin__centerMapBasedOnMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin._getPostmortemCenterEntry (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin.initControlMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin.updateControlMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.CenteredPersonalEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ClassicTeleportPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ClassicTeleportPlugin.onMinimapClicked (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ClassicTeleportPlugin — INHERITS → gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin._EquipmentsPlugin__onEquipmentMarkerShown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin._getSymbolFromMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.EquipmentsPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin._LSAreaMarkerEntriesPlugin__checkReplayFeedback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin._LSAreaMarkerEntriesPlugin__onReplyFeedbackReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin._addEntryEx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin._getMarkerFromTargetID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin.createMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin.setEntryParameters (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin.setHasAnimation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaMarkerEntriesPlugin — INHERITS → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaStaticMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaStaticMarkerPlugin._addEntry (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSAreaStaticMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.plugins.AreaStaticMarkerPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSArenaPhasesComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSEquipmentsPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSEquipmentsPlugin._getSymbolFromMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSEquipmentsPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.plugins.EquipmentsPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSEquipmentsPlugin — INHERITS → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMarkerComponentNames — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._createFlashComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._getSafeZoneScale (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._onShowDeathZone (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._processMinimapSize (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent._setupPlugins (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent.changeMinimapZoom (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent.getVisualBounds (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent.setEntryParameters (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent.setMinimapCenterEntry (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapComponent — INHERITS → last_stand.gui.scaleform.daapi.view.meta.LSMinimapMeta.LSMinimapMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapMeta.as_setMapDimensionsS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapMeta.as_setZoomModeS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapMeta — INHERITS → gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin._getClickPosition (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin._getIdByBaseNumber (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin._getNearestMarkerEntity (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin._make3DPingEntity (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin._processCommandByPosition (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.plugins.MinimapPingPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapPingPlugin — INHERITS → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin._addEntry (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin._getDisplayedVehicleClassTag (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin._onHideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin.lsBattleGuiCtrl (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.plugins.ArenaVehiclesPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapVehiclesPlugin — INHERITS → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin._onShowDeathZone (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin._setMinimapCenter (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin.initControlMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin.updateControlMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSPersonalEntriesPlugin — INHERITS → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSMinimapScaleMixin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSTeleportPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSTeleportPlugin._getClickPosition (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.LSTeleportPlugin — INHERITS → gui.Scaleform.daapi.view.battle.classic.minimap.ClassicTeleportPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MINIMAP_SCALE_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MarkerType — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MarkerType.getEnumValueByName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.clear (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.getID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.getMatrix (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.isActive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.setActive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry.setMatrix (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapEntry — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._MinimapPingPlugin__handleKeyDownEvent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._MinimapPingPlugin__handleKeyUpEvent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._MinimapPingPlugin__haveHintsLeft (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._getClickPosition (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._getIdByBaseNumber (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._getNearestLocationIDForPosition (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._make3DGoingToPing (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._make3DPingBases (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._make3DSPGAimArea (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._processCommandByPosition (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._processReplyCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._replyPing3DMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._setupKeyBindingEvents (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin._specialMinimapCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin.getHintSection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin.onMinimapClicked (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin.updateControlMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.MinimapPingPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.plugins.SimpleMinimapPingPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.ReplyState — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._addEntry (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._delEntry (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._invoke (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInArcadeMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInArtyMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInFreeCamMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInPostmortemMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInRespawnDeath (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInStrategicMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isInVideoMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._isVehicleSelection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._move (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._playSound2D (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._setActive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin._setMatrix (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.applyNewSize (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.fini (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.init (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.initControlMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.onMinimapClicked (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.setSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.updateControlMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin.updateSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.SimplePlugin — INHERITS → gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._StaticDeathZoneVisual__getCurrentColor (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._StaticDeathZoneVisual__onSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._drawBorders (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._hideBorders (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._onArenaBorderTypeChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._onAvatarReady (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._onEntityActiveChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._removeBorders (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._updateBorderDrawType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.getClosestPoint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.getClosestPointInverted (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.getDimensions (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.getPolygon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.hide (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.onDestroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.resize (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual.show (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual._spaceID (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap.StaticDeathZoneVisual — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap._C_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap — IMPORTS → BattleReplay (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap — IMPORTS → GUI (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap — IMPORTS → Math (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap — IMPORTS → gui.Scaleform.daapi.view.battle.shared.minimap.settings (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.minimap.minimap — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:55Z | runtime_introspection | Read-only REPL inventory: 245 symbols and 244 relationships.
