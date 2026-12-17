# grinch.gui.Scaleform.daapi.view.battle.minimap runtime API

- Module: grinch.gui.Scaleform.daapi.view.battle.minimap
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:39Z
- Symbols: 105
- Resources: 0

## Runtime symbols

### grinch.gui.Scaleform.daapi.view.battle.minimap

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ArenaVehiclesPlugin", 
    "BIG_PRESENT_CARRIER_ENTRY", 
    "ClassicMinimapComponent", 
    "GrinchArenaVehiclesPlugin", 
    "GrinchMinimapComponent", 
    "GrinchVehicleEntry", 
    "PLAYER_GUI_PROPS", 
    "PLAYER_TEAMS", 
    "VEHICLE_CLASS", 
    "VEHICLE_LOCATION", 
    "VehicleEntry", 
    "_PLATOON_CLASS_TAGS", 
    "_PLATOON_LABEL_PREFIX", 
    "_PLATOON_TEAMS", 
    "_logger", 
    "absolute_import", 
    "getScoreComponent", 
    "isMastersSlave", 
    "isTurret", 
    "logging", 
    "matrix_factory", 
    "splitVehiclePresentPoints", 
    "typing", 
    "viewitems"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin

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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__addEntryToPool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearAoIToFarCallback

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearDestroyCallback

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__getSpottedAnimation

- Kind: method
- Signature: (self, entry, isSpotted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleAoIToFarCallback

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleDestroyCallback

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleShowExtendedInfo

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleAdded

- Kind: method
- Signature: (self, vProxy, vInfo, guiProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleRemoved

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onTeamChanged

- Kind: method
- Signature: (self, teamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__playSpottedSound

- Kind: method
- Signature: (entry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setActive

- Kind: method
- Signature: (self, entry, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAlive

- Kind: method
- Signature: (self, vehicleID, entry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAoIToFarCallback

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyCallback

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyed

- Kind: method
- Signature: (self, vehicleID, entry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setGUILabel

- Kind: method
- Signature: (self, entry, guiLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setLocationAndMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showFeatures

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showMinimapHP

- Kind: method
- Signature: (self, showHp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showVehicleHp

- Kind: method
- Signature: (self, vehicleId, entryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__switchToVehicle

- Kind: method
- Signature: (self, prevCtrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._convertSettingToFeatures

- Kind: method
- Signature: (self, value, previous, settingsType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getDisplayedName

- Kind: method
- Signature: (self, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getDisplayedVehicleClassTag

- Kind: method
- Signature: (self, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getGuiPropsName

- Kind: method
- Signature: (self, guiProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getIsObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getPlayerVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getSymbolName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._hideVehicle

- Kind: method
- Signature: (self, entry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._notifyVehicleAdded

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._notifyVehicleRemoved

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._onMinimapFeedbackReceived

- Kind: method
- Signature: (self, eventID, entityID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._onVehicleHealthChanged

- Kind: method
- Signature: (self, vehicleID, currH, maxH)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._setInAoI

- Kind: method
- Signature: (self, entry, isInAoI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._setVehicleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._showVehicle

- Kind: method
- Signature: (self, vehicleID, location)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._skipMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.getVehiclePosition

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.setSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.setShowMinimapHP

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.updateControlMode

- Kind: method
- Signature: (self, mode, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.updatePositions

- Kind: method
- Signature: (self, iterator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.updateSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin", 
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

### grinch.gui.Scaleform.daapi.view.battle.minimap.BIG_PRESENT_CARRIER_ENTRY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CONTAINER", 
    "SYMBOL", 
    "TRANSFORM_PROPS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_setupPlugins", 
    "getMinimapDimensions", 
    "hasMinimapGrid"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/minimap.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent.getMinimapDimensions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/minimap.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent.hasMinimapGrid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/minimap.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_GrinchArenaVehiclesPlugin__addCarrierEntry", 
    "_GrinchArenaVehiclesPlugin__delCarrierEntry", 
    "_GrinchArenaVehiclesPlugin__findCarrierEntryID", 
    "_GrinchArenaVehiclesPlugin__isBigPresentCarrier", 
    "_GrinchArenaVehiclesPlugin__onVehiclePointsUpdated", 
    "_GrinchArenaVehiclesPlugin__setCarrier", 
    "_GrinchArenaVehiclesPlugin__updateCarrierEntry", 
    "_delEntryEx", 
    "_setActive", 
    "_setMatrix", 
    "_setVehicleInfo", 
    "_showVehicle", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.ArenaVehiclesPlugin"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__addCarrierEntry

- Kind: method
- Signature: (self, vehicleID, matrix, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "matrix", 
      "active"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/minimap.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__delCarrierEntry

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/minimap.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__findCarrierEntryID

- Kind: method
- Signature: (self, vehicleEntryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleEntryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/minimap.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__isBigPresentCarrier

- Kind: method
- Signature: (self, scoreCmp, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "scoreCmp", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/minimap.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__onVehiclePointsUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/minimap.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__setCarrier

- Kind: method
- Signature: (self, vehicleID, isCarrier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isCarrier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/minimap.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__updateCarrierEntry

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/minimap.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._delEntryEx

- Kind: method
- Signature: (self, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/minimap.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._setActive

- Kind: method
- Signature: (self, entryID, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entryID", 
      "active"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/minimap.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._setMatrix

- Kind: method
- Signature: (self, entryID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entryID", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/minimap.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._setVehicleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin", 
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
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/minimap.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._showVehicle

- Kind: method
- Signature: (self, vehicleID, location)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "location"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/minimap.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/minimap.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/minimap.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchMinimapComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_setupPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchMinimapComponent._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchMinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/minimap.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchVehicleEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_isTurret", 
    "getSpottedAnimation", 
    "setTurret"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchVehicleEntry.getSpottedAnimation

- Kind: method
- Signature: (self, pool)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchVehicleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pool"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/minimap.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchVehicleEntry.setTurret

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchVehicleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/minimap.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VEHICLE_CLASS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": []
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VEHICLE_LOCATION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AOI", 
    "AOI_TO_FAR", 
    "FAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_classTag", 
    "_guiLabel", 
    "_isAlive", 
    "_isEnemy", 
    "_isInAoI", 
    "_location", 
    "_spottedCount", 
    "_spottedTime", 
    "getActualSpottedCount", 
    "getClassTag", 
    "getGUILabel", 
    "getLocation", 
    "getSpottedAnimation", 
    "isAlive", 
    "isEnemy", 
    "isInAoI", 
    "setAlive", 
    "setGUILabel", 
    "setInAoI", 
    "setLocation", 
    "setVehicleInfo", 
    "updatePosition", 
    "wasSpotted"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.getActualSpottedCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/entries.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.getClassTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/entries.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.getGUILabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/entries.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.getLocation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/entries.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.getSpottedAnimation

- Kind: method
- Signature: (self, pool)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pool"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/entries.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/entries.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.isEnemy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/entries.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.isInAoI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/entries.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.setAlive

- Kind: method
- Signature: (self, isAlive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/entries.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.setGUILabel

- Kind: method
- Signature: (self, guiLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guiLabel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/entries.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.setInAoI

- Kind: method
- Signature: (self, isInAoI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInAoI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/entries.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.setLocation

- Kind: method
- Signature: (self, location)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "location"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/entries.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.setVehicleInfo

- Kind: method
- Signature: (self, isEnemy, guiLabel, classTag, isAlive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isEnemy", 
      "guiLabel", 
      "classTag", 
      "isAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/entries.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.updatePosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/entries.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.wasSpotted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/entries.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap._PLATOON_LABEL_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.getScoreComponent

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
    "filename": "grinch/scripts/client/grinch/cgf/presents.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.isMastersSlave

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vInfo", 
      "sessionProvider"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/grinch_hud.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.isTurret

- Kind: function
- Signature: (vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/minimap.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.splitVehiclePresentPoints

- Kind: function
- Signature: (presents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "presents"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/shared_helpers.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.minimap.viewitems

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
    "first_line": 272, 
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

- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__addEntryToPool (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearAoIToFarCallback (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearDestroyCallback (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__getSpottedAnimation (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleAoIToFarCallback (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleDestroyCallback (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleShowExtendedInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleAdded (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleRemoved (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onTeamChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__playSpottedSound (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setActive (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAlive (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAoIToFarCallback (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyCallback (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyed (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setGUILabel (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setLocationAndMatrix (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showFeatures (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showMinimapHP (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showVehicleHp (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__switchToVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._convertSettingToFeatures (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getDisplayedName (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getDisplayedVehicleClassTag (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getGuiPropsName (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getIsObserver (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getPlayerVehicleID (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._getSymbolName (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._hideVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._notifyVehicleAdded (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._notifyVehicleRemoved (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._onMinimapFeedbackReceived (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._onVehicleFeedbackReceived (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._onVehicleHealthChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._setInAoI (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._setVehicleInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._showVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin._skipMarker (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.addVehicleInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.getVehiclePosition (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.invalidateArenaInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.invalidatePlayerStatus (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.invalidateVehicleStatus (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.invalidateVehiclesInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.setSettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.setShowMinimapHP (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.stop (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.updateControlMode (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.updatePositions (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.updateSettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin.updateVehiclesInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ArenaVehiclesPlugin — INHERITS → gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.minimap.BIG_PRESENT_CARRIER_ENTRY — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent._setupPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent.getMinimapDimensions (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent.hasMinimapGrid (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.ClassicMinimapComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__addCarrierEntry (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__delCarrierEntry (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__findCarrierEntryID (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__isBigPresentCarrier (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__onVehiclePointsUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__setCarrier (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._GrinchArenaVehiclesPlugin__updateCarrierEntry (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._delEntryEx (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._setActive (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._setMatrix (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._setVehicleInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin._showVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin.stop (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchArenaVehiclesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.plugins.ArenaVehiclesPlugin (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchMinimapComponent — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchMinimapComponent._setupPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchMinimapComponent — INHERITS → gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchVehicleEntry — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchVehicleEntry.getSpottedAnimation (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchVehicleEntry — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchVehicleEntry.setTurret (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.GrinchVehicleEntry — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.entries.VehicleEntry (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VEHICLE_LOCATION — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.getActualSpottedCount (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.getClassTag (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.getGUILabel (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.getLocation (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.getSpottedAnimation (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.isAlive (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.isEnemy (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.isInAoI (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.setAlive (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.setGUILabel (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.setInAoI (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.setLocation (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.setVehicleInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.updatePosition (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry.wasSpotted (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.minimap.VehicleEntry — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.entries.MinimapEntry (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.minimap — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.Scaleform.daapi.view.battle.minimap — IMPORTS → gui.battle_control.matrix_factory (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.minimap — IMPORTS → logging (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.minimap — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:39Z | runtime_introspection | Read-only REPL inventory: 105 symbols and 101 relationships.
