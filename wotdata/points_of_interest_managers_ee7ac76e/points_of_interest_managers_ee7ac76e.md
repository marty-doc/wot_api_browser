# points_of_interest.managers runtime API

- Module: points_of_interest.managers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:24Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### points_of_interest.managers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CGF", 
    "PoiCaptureBlockerStateComponent", 
    "PoiSoundSystem", 
    "PoiStateComponent", 
    "PoiStateCreateSystem", 
    "PoiStateUIListenerComponent", 
    "PoiStateUpdateMask", 
    "PoiStateUpdateSystem", 
    "PoiStatus", 
    "PoiVehicleStateComponent", 
    "PoiViewStateSystem", 
    "PointViewStateUpdater", 
    "SoundGroups", 
    "VehicleViewStateUpdater", 
    "absolute_import", 
    "typing", 
    "viewvalues"
  ]
}

### points_of_interest.managers.PoiCaptureBlockerStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "blockReasons", 
    "id", 
    "poiState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### points_of_interest.managers.PoiSoundSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "Reactions", 
    "StateActivated", 
    "StateDeactivated", 
    "StateIterate", 
    "TransformAccess", 
    "_PoiSoundSystem__POI_AVAILABLE", 
    "_PoiSoundSystem__POI_CAPTURED_BY_ALLY", 
    "_PoiSoundSystem__POI_CAPTURED_BY_ENEMY", 
    "_PoiSoundSystem__POI_NOT_AVAILABLE", 
    "_PoiSoundSystem__POI_START_CAPTURE_BY_ENEMY", 
    "_PoiSoundSystem__POI_STOP_CAPTURE_BY_ENEMY", 
    "_PoiSoundSystem__get3d", 
    "_PoiSoundSystem__getSoundObjName", 
    "_PoiSoundSystem__isAllyCapture", 
    "_PoiSoundSystem__play2d", 
    "_PoiSoundSystem__play3D", 
    "_PoiSoundSystem__stop3D", 
    "_PoiSoundSystem__update", 
    "commonUpdate", 
    "onMappingUnloaded", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__get3d

- Kind: method
- Signature: (self, soundName, soundObjName, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.PoiSoundSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "soundName", 
      "soundObjName", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__getSoundObjName

- Kind: method
- Signature: (self, soundName, poiID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.PoiSoundSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "soundName", 
      "poiID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__isAllyCapture

- Kind: method
- Signature: (invader)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.PoiSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "invader"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__play2d

- Kind: method
- Signature: (soundName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.PoiSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "soundName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__play3D

- Kind: method
- Signature: (self, soundName, poiID, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.PoiSoundSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "soundName", 
      "poiID", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__stop3D

- Kind: method
- Signature: (self, soundObjName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.PoiSoundSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundObjName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__update

- Kind: method
- Signature: (self, poiState, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.PoiSoundSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "poiState", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.PoiSoundSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.PoiSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.PoiSoundSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.PoiSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.PoiSoundSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.PoiSoundSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.PoiStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_invader", 
    "_progress", 
    "_status", 
    "_updatedFields", 
    "id", 
    "invader", 
    "progress", 
    "resetUpdatedFields", 
    "status", 
    "type", 
    "updatedFields"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### points_of_interest.managers.PoiStateComponent.invader

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "points_of_interest.managers.PoiStateComponent"
}

### points_of_interest.managers.PoiStateComponent.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "points_of_interest.managers.PoiStateComponent"
}

### points_of_interest.managers.PoiStateComponent.resetUpdatedFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.PoiStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/components.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.PoiStateComponent.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "points_of_interest.managers.PoiStateComponent"
}

### points_of_interest.managers.PoiStateComponent.updatedFields

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.managers.PoiStateComponent"
}

### points_of_interest.managers.PoiStateCreateSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ListenersIterate", 
    "Reactions", 
    "StateActivated", 
    "StateDeactivated", 
    "StateIterate", 
    "VehicleStateActivated", 
    "VehicleStateDeactivated", 
    "VehicleStateIterate", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### points_of_interest.managers.PoiStateCreateSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.PoiStateCreateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.PoiStateUIListenerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "listener"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### points_of_interest.managers.PoiStateUpdateMask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "INVADER", 
    "NONE", 
    "PROGRESS", 
    "STATUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### points_of_interest.managers.PoiStateUpdateSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ListenersIterate", 
    "Reactions", 
    "StateAccess", 
    "StateIterate", 
    "getStateAccess", 
    "getStates", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### points_of_interest.managers.PoiStateUpdateSystem.getStateAccess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.PoiStateUpdateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.PoiStateUpdateSystem.getStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.PoiStateUpdateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.PoiStateUpdateSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.PoiStateUpdateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.PoiStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVE", 
    "CAPTURING", 
    "COOLDOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### points_of_interest.managers.PoiVehicleStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "id"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### points_of_interest.managers.PoiViewStateSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BlockerVehicleStatesAccess", 
    "BlockerVehicleStatesActivated", 
    "BlockerVehicleStatesDeactivated", 
    "BlockerVehicleStatesIterate", 
    "PointStateAccess", 
    "PointStateActivated", 
    "PointStateDeactivated", 
    "PointStateIterate", 
    "Reactions", 
    "_PoiViewStateSystem__pointViewStateUpdate", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### points_of_interest.managers.PoiViewStateSystem._PoiViewStateSystem__pointViewStateUpdate

- Kind: method
- Signature: (self, pointState, captureBlockerStateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.PoiViewStateSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pointState", 
      "captureBlockerStateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.PoiViewStateSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.PoiViewStateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.PoiViewStateSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.PoiViewStateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.PointViewStateUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getViewState", 
    "_getViewStateID"
  ], 
  "bases": [
    "points_of_interest.poi_view_states._ViewStateUpdater"
  ]
}

### points_of_interest.managers.PointViewStateUpdater._getViewState

- Kind: method
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.PointViewStateUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/poi_view_states.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.PointViewStateUpdater._getViewStateID

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.PointViewStateUpdater", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/poi_view_states.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.VehicleViewStateUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getViewState", 
    "_getViewStateID"
  ], 
  "bases": [
    "points_of_interest.poi_view_states._ViewStateUpdater"
  ]
}

### points_of_interest.managers.VehicleViewStateUpdater._getViewState

- Kind: method
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.VehicleViewStateUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/poi_view_states.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.VehicleViewStateUpdater._getViewStateID

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "points_of_interest.managers.VehicleViewStateUpdater", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/poi_view_states.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### points_of_interest.managers.viewvalues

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

- points_of_interest.managers.PoiCaptureBlockerStateComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- points_of_interest.managers.PoiSoundSystem — DECLARES_METHOD → points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__get3d (Runtime class dictionary)
- points_of_interest.managers.PoiSoundSystem — DECLARES_METHOD → points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__getSoundObjName (Runtime class dictionary)
- points_of_interest.managers.PoiSoundSystem — DECLARES_METHOD → points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__isAllyCapture (Runtime class dictionary)
- points_of_interest.managers.PoiSoundSystem — DECLARES_METHOD → points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__play2d (Runtime class dictionary)
- points_of_interest.managers.PoiSoundSystem — DECLARES_METHOD → points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__play3D (Runtime class dictionary)
- points_of_interest.managers.PoiSoundSystem — DECLARES_METHOD → points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__stop3D (Runtime class dictionary)
- points_of_interest.managers.PoiSoundSystem — DECLARES_METHOD → points_of_interest.managers.PoiSoundSystem._PoiSoundSystem__update (Runtime class dictionary)
- points_of_interest.managers.PoiSoundSystem — DECLARES_METHOD → points_of_interest.managers.PoiSoundSystem.commonUpdate (Runtime class dictionary)
- points_of_interest.managers.PoiSoundSystem — DECLARES_METHOD → points_of_interest.managers.PoiSoundSystem.onMappingUnloaded (Runtime class dictionary)
- points_of_interest.managers.PoiSoundSystem — DECLARES_METHOD → points_of_interest.managers.PoiSoundSystem.periodUpdate (Runtime class dictionary)
- points_of_interest.managers.PoiSoundSystem — INHERITS → CGF.System (Runtime class __bases__)
- points_of_interest.managers.PoiStateComponent — DECLARES_METHOD → points_of_interest.managers.PoiStateComponent.resetUpdatedFields (Runtime class dictionary)
- points_of_interest.managers.PoiStateComponent — DECLARES_PROPERTY → points_of_interest.managers.PoiStateComponent.invader (Runtime property descriptor)
- points_of_interest.managers.PoiStateComponent — DECLARES_PROPERTY → points_of_interest.managers.PoiStateComponent.progress (Runtime property descriptor)
- points_of_interest.managers.PoiStateComponent — DECLARES_PROPERTY → points_of_interest.managers.PoiStateComponent.status (Runtime property descriptor)
- points_of_interest.managers.PoiStateComponent — DECLARES_PROPERTY → points_of_interest.managers.PoiStateComponent.updatedFields (Runtime property descriptor)
- points_of_interest.managers.PoiStateComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- points_of_interest.managers.PoiStateCreateSystem — DECLARES_METHOD → points_of_interest.managers.PoiStateCreateSystem.update (Runtime class dictionary)
- points_of_interest.managers.PoiStateCreateSystem — INHERITS → CGF.System (Runtime class __bases__)
- points_of_interest.managers.PoiStateUIListenerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- points_of_interest.managers.PoiStateUpdateMask — INHERITS → enum.IntEnum (Runtime class __bases__)
- points_of_interest.managers.PoiStateUpdateSystem — DECLARES_METHOD → points_of_interest.managers.PoiStateUpdateSystem.getStateAccess (Runtime class dictionary)
- points_of_interest.managers.PoiStateUpdateSystem — DECLARES_METHOD → points_of_interest.managers.PoiStateUpdateSystem.getStates (Runtime class dictionary)
- points_of_interest.managers.PoiStateUpdateSystem — DECLARES_METHOD → points_of_interest.managers.PoiStateUpdateSystem.periodUpdate (Runtime class dictionary)
- points_of_interest.managers.PoiStateUpdateSystem — INHERITS → CGF.System (Runtime class __bases__)
- points_of_interest.managers.PoiStatus — INHERITS → enum.IntEnum (Runtime class __bases__)
- points_of_interest.managers.PoiVehicleStateComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- points_of_interest.managers.PoiViewStateSystem — DECLARES_METHOD → points_of_interest.managers.PoiViewStateSystem._PoiViewStateSystem__pointViewStateUpdate (Runtime class dictionary)
- points_of_interest.managers.PoiViewStateSystem — DECLARES_METHOD → points_of_interest.managers.PoiViewStateSystem.commonUpdate (Runtime class dictionary)
- points_of_interest.managers.PoiViewStateSystem — DECLARES_METHOD → points_of_interest.managers.PoiViewStateSystem.periodUpdate (Runtime class dictionary)
- points_of_interest.managers.PoiViewStateSystem — INHERITS → CGF.System (Runtime class __bases__)
- points_of_interest.managers.PointViewStateUpdater — DECLARES_METHOD → points_of_interest.managers.PointViewStateUpdater._getViewState (Runtime class dictionary)
- points_of_interest.managers.PointViewStateUpdater — DECLARES_METHOD → points_of_interest.managers.PointViewStateUpdater._getViewStateID (Runtime class dictionary)
- points_of_interest.managers.PointViewStateUpdater — INHERITS → points_of_interest.poi_view_states._ViewStateUpdater (Runtime class __bases__)
- points_of_interest.managers.VehicleViewStateUpdater — DECLARES_METHOD → points_of_interest.managers.VehicleViewStateUpdater._getViewState (Runtime class dictionary)
- points_of_interest.managers.VehicleViewStateUpdater — DECLARES_METHOD → points_of_interest.managers.VehicleViewStateUpdater._getViewStateID (Runtime class dictionary)
- points_of_interest.managers.VehicleViewStateUpdater — INHERITS → points_of_interest.poi_view_states._ViewStateUpdater (Runtime class __bases__)
- points_of_interest.managers — IMPORTS → CGF (Runtime module namespace reference)
- points_of_interest.managers — IMPORTS → SoundGroups (Runtime module namespace reference)
- points_of_interest.managers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:24Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 41 relationships.
