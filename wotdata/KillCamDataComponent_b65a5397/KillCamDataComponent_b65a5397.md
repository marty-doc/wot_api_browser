# KillCamDataComponent runtime API

- Module: KillCamDataComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:56Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### KillCamDataComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_LOG_SHELL_TYPES", 
    "BigWorld", 
    "CGF", 
    "KILL_CAM_STATUS_CODE", 
    "KillCamDataComponent", 
    "Math", 
    "Sequence", 
    "SimulatedVehicleType", 
    "StateSwitcherComponent", 
    "VehicleSequenceParamsAttachedComponent", 
    "_UNSPOTTED_MARKER_DISTANCE_FACTOR", 
    "_UNSPOTTED_PIVOT_DISTANCE_FACTOR", 
    "_logger", 
    "absolute_import", 
    "calculateSPGTrajectory", 
    "decodeGunAngles", 
    "division", 
    "first", 
    "getItemByCompactDescr", 
    "logging"
  ]
}

### KillCamDataComponent.BATTLE_LOG_SHELL_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HE_LEGACY_NO_STUN", 
    "HE_LEGACY_STUN", 
    "HE_MODERN", 
    "HOLLOW_CHARGE", 
    "SMOKE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getIndex", 
    "getShellType", 
    "getType"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### KillCamDataComponent.BATTLE_LOG_SHELL_TYPES.getIndex

- Kind: method
- Signature: (cls, shellDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "KillCamDataComponent.BATTLE_LOG_SHELL_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "shellDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### KillCamDataComponent.BATTLE_LOG_SHELL_TYPES.getShellType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "KillCamDataComponent.BATTLE_LOG_SHELL_TYPES", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "shellDescr", 
      "withGold"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### KillCamDataComponent.BATTLE_LOG_SHELL_TYPES.getType

- Kind: method
- Signature: (cls, shellDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "KillCamDataComponent.BATTLE_LOG_SHELL_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "shellDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### KillCamDataComponent.KILL_CAM_STATUS_CODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALLY_SHOT", 
    "FOW_NOT_SUPPORTED", 
    "INCORRECT_SERVER_DATA", 
    "NO_SHOT", 
    "SUCCESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### KillCamDataComponent.KillCamDataComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_KillCamDataComponent__captureKillCamSimulationData", 
    "_KillCamDataComponent__captureUnspottedVehSimulationData", 
    "_KillCamDataComponent__captureVehSimulationData", 
    "_KillCamDataComponent__collectOtherVehiclesForKillCam", 
    "_KillCamDataComponent__getAttackerData", 
    "_KillCamDataComponent__getDynAttachmentsInfo", 
    "_KillCamDataComponent__getGunAngles", 
    "_KillCamDataComponent__getTurretAndGunSpeed", 
    "_KillCamDataComponent__isRicochet", 
    "_KillCamDataComponent__killerIsSpotted", 
    "_KillCamDataComponent__setupTrajectory", 
    "_KillCamDataComponent__unpackShellData", 
    "_KillCamDataComponent__updateLateAttackerData", 
    "_KillCamDataComponent__updateSimulationData", 
    "getSimulationData", 
    "set_capturedKillCamData"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__captureKillCamSimulationData

- Kind: method
- Signature: (self, vehicles, playerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "KillCamDataComponent.KillCamDataComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicles", 
      "playerID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/KillCamDataComponent.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__captureUnspottedVehSimulationData

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "KillCamDataComponent.KillCamDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/KillCamDataComponent.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__captureVehSimulationData

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "KillCamDataComponent.KillCamDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/KillCamDataComponent.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__collectOtherVehiclesForKillCam

- Kind: method
- Signature: (self, vehicles, attackerID, playerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "KillCamDataComponent.KillCamDataComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicles", 
      "attackerID", 
      "playerID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/KillCamDataComponent.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__getAttackerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "KillCamDataComponent.KillCamDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/KillCamDataComponent.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__getDynAttachmentsInfo

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "KillCamDataComponent.KillCamDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/KillCamDataComponent.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__getGunAngles

- Kind: method
- Signature: (self, veh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "KillCamDataComponent.KillCamDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "veh"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/KillCamDataComponent.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__getTurretAndGunSpeed

- Kind: method
- Signature: (self, veh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "KillCamDataComponent.KillCamDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "veh"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/KillCamDataComponent.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__isRicochet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "KillCamDataComponent.KillCamDataComponent"
}

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__killerIsSpotted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "KillCamDataComponent.KillCamDataComponent"
}

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__setupTrajectory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "KillCamDataComponent.KillCamDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/KillCamDataComponent.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__unpackShellData

- Kind: method
- Signature: (self, shellCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "KillCamDataComponent.KillCamDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellCompDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/KillCamDataComponent.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__updateLateAttackerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "KillCamDataComponent.KillCamDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/KillCamDataComponent.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__updateSimulationData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "KillCamDataComponent.KillCamDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/KillCamDataComponent.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### KillCamDataComponent.KillCamDataComponent.getSimulationData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "KillCamDataComponent.KillCamDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/KillCamDataComponent.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### KillCamDataComponent.KillCamDataComponent.set_capturedKillCamData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "KillCamDataComponent.KillCamDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/KillCamDataComponent.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### KillCamDataComponent.Sequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "DEFAULT_LAYER_IDX", 
    "Paused", 
    "Running", 
    "State", 
    "Stopped", 
    "TRANSITION_LAYER_IDX", 
    "TRANSITION_LAYER_NAME", 
    "activeLayerIdx", 
    "activeLayerName", 
    "addPauseReaction", 
    "addStartReaction", 
    "addStopReaction", 
    "duration", 
    "getDurationByLayerName", 
    "layerNames", 
    "pause", 
    "removePauseReaction", 
    "removeStartReaction", 
    "removeStopReaction", 
    "requestLayerChange", 
    "requestLayerChangeByName", 
    "requestTime", 
    "speed", 
    "start", 
    "state", 
    "stop", 
    "syncSubSequences", 
    "time", 
    "transition"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### KillCamDataComponent.Sequence.activeLayerIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "KillCamDataComponent.Sequence"
}

### KillCamDataComponent.Sequence.activeLayerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "KillCamDataComponent.Sequence"
}

### KillCamDataComponent.Sequence.addPauseReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addPauseReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "KillCamDataComponent.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addPauseReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### KillCamDataComponent.Sequence.addStartReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addStartReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "KillCamDataComponent.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addStartReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### KillCamDataComponent.Sequence.addStopReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addStopReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "KillCamDataComponent.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addStopReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### KillCamDataComponent.Sequence.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "KillCamDataComponent.Sequence"
}

### KillCamDataComponent.Sequence.getDurationByLayerName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDurationByLayerName(self: GenericComponents.Sequence, arg0: unicode) -> Optional[float]


Attributes JSON:
{
  "owner_class": "KillCamDataComponent.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDurationByLayerName(self: GenericComponents.Sequence, arg0: unicode) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

### KillCamDataComponent.Sequence.layerNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "KillCamDataComponent.Sequence"
}

### KillCamDataComponent.Sequence.pause

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pause(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "KillCamDataComponent.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "pause(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### KillCamDataComponent.Sequence.removePauseReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removePauseReaction(self: GenericComponents.Sequence, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "KillCamDataComponent.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removePauseReaction(self: GenericComponents.Sequence, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### KillCamDataComponent.Sequence.removeStartReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeStartReaction(self: GenericComponents.Sequence, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "KillCamDataComponent.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeStartReaction(self: GenericComponents.Sequence, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### KillCamDataComponent.Sequence.removeStopReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeStopReaction(self: GenericComponents.Sequence, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "KillCamDataComponent.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeStopReaction(self: GenericComponents.Sequence, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### KillCamDataComponent.Sequence.requestLayerChange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestLayerChange(self: GenericComponents.Sequence, requestedLayerIdx: int, transitionTime: float = 0.0, keyType: GenericComponents.SequenceKeyType = SequenceKeyType.Linear) -> None


Attributes JSON:
{
  "owner_class": "KillCamDataComponent.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestLayerChange(self: GenericComponents.Sequence, requestedLayerIdx: int, transitionTime: float = 0.0, keyType: GenericComponents.SequenceKeyType = SequenceKeyType.Linear) -> None\n", 
    "kind": "native_callable"
  }
}

### KillCamDataComponent.Sequence.requestLayerChangeByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestLayerChangeByName(self: GenericComponents.Sequence, layerName: unicode, transitionTime: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "KillCamDataComponent.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestLayerChangeByName(self: GenericComponents.Sequence, layerName: unicode, transitionTime: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### KillCamDataComponent.Sequence.requestTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestTime(self: GenericComponents.Sequence, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "KillCamDataComponent.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestTime(self: GenericComponents.Sequence, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### KillCamDataComponent.Sequence.speed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "KillCamDataComponent.Sequence"
}

### KillCamDataComponent.Sequence.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

start(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "KillCamDataComponent.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "start(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### KillCamDataComponent.Sequence.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "KillCamDataComponent.Sequence"
}

### KillCamDataComponent.Sequence.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "KillCamDataComponent.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### KillCamDataComponent.Sequence.syncSubSequences

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

syncSubSequences(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "KillCamDataComponent.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "syncSubSequences(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### KillCamDataComponent.Sequence.time

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "KillCamDataComponent.Sequence"
}

### KillCamDataComponent.Sequence.transition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "KillCamDataComponent.Sequence"
}

### KillCamDataComponent.SimulatedVehicleType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ATTACKER", 
    "PLAYER", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### KillCamDataComponent.StateSwitcherComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CRITICAL_STATE", 
    "DAMAGED_STATE", 
    "NONE_STATE", 
    "NORMAL_STATE", 
    "getState", 
    "requestState"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### KillCamDataComponent.StateSwitcherComponent.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getState(self: GenericComponents.StateSwitcherComponent) -> int


Attributes JSON:
{
  "owner_class": "KillCamDataComponent.StateSwitcherComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getState(self: GenericComponents.StateSwitcherComponent) -> int\n", 
    "kind": "native_callable"
  }
}

### KillCamDataComponent.StateSwitcherComponent.requestState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestState(self: GenericComponents.StateSwitcherComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "KillCamDataComponent.StateSwitcherComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestState(self: GenericComponents.StateSwitcherComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### KillCamDataComponent.VehicleSequenceParamsAttachedComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### KillCamDataComponent._UNSPOTTED_MARKER_DISTANCE_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### KillCamDataComponent._UNSPOTTED_PIVOT_DISTANCE_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### KillCamDataComponent._logger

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

### KillCamDataComponent.calculateSPGTrajectory

- Kind: function
- Signature: (start, end, velocity, gravity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "start", 
      "end", 
      "velocity", 
      "gravity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_mode_helpers/kill_cam_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### KillCamDataComponent.decodeGunAngles

- Kind: function
- Signature: (code, pitchLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "code", 
      "pitchLimits"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/gun_rotation_shared.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### KillCamDataComponent.first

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

### KillCamDataComponent.getItemByCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5012, 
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

- KillCamDataComponent.BATTLE_LOG_SHELL_TYPES — DECLARES_METHOD → KillCamDataComponent.BATTLE_LOG_SHELL_TYPES.getIndex (Runtime class dictionary)
- KillCamDataComponent.BATTLE_LOG_SHELL_TYPES — DECLARES_METHOD → KillCamDataComponent.BATTLE_LOG_SHELL_TYPES.getShellType (Runtime class dictionary)
- KillCamDataComponent.BATTLE_LOG_SHELL_TYPES — DECLARES_METHOD → KillCamDataComponent.BATTLE_LOG_SHELL_TYPES.getType (Runtime class dictionary)
- KillCamDataComponent.BATTLE_LOG_SHELL_TYPES — INHERITS → enum.IntEnum (Runtime class __bases__)
- KillCamDataComponent.KILL_CAM_STATUS_CODE — INHERITS → enum.IntEnum (Runtime class __bases__)
- KillCamDataComponent.KillCamDataComponent — DECLARES_METHOD → KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__captureKillCamSimulationData (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent — DECLARES_METHOD → KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__captureUnspottedVehSimulationData (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent — DECLARES_METHOD → KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__captureVehSimulationData (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent — DECLARES_METHOD → KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__collectOtherVehiclesForKillCam (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent — DECLARES_METHOD → KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__getAttackerData (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent — DECLARES_METHOD → KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__getDynAttachmentsInfo (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent — DECLARES_METHOD → KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__getGunAngles (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent — DECLARES_METHOD → KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__getTurretAndGunSpeed (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent — DECLARES_METHOD → KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__setupTrajectory (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent — DECLARES_METHOD → KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__unpackShellData (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent — DECLARES_METHOD → KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__updateLateAttackerData (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent — DECLARES_METHOD → KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__updateSimulationData (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent — DECLARES_METHOD → KillCamDataComponent.KillCamDataComponent.getSimulationData (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent — DECLARES_METHOD → KillCamDataComponent.KillCamDataComponent.set_capturedKillCamData (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent — DECLARES_PROPERTY → KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__isRicochet (Runtime property descriptor)
- KillCamDataComponent.KillCamDataComponent — DECLARES_PROPERTY → KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__killerIsSpotted (Runtime property descriptor)
- KillCamDataComponent.KillCamDataComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- KillCamDataComponent.Sequence — DECLARES_METHOD → KillCamDataComponent.Sequence.addPauseReaction (Runtime class dictionary)
- KillCamDataComponent.Sequence — DECLARES_METHOD → KillCamDataComponent.Sequence.addStartReaction (Runtime class dictionary)
- KillCamDataComponent.Sequence — DECLARES_METHOD → KillCamDataComponent.Sequence.addStopReaction (Runtime class dictionary)
- KillCamDataComponent.Sequence — DECLARES_METHOD → KillCamDataComponent.Sequence.getDurationByLayerName (Runtime class dictionary)
- KillCamDataComponent.Sequence — DECLARES_METHOD → KillCamDataComponent.Sequence.pause (Runtime class dictionary)
- KillCamDataComponent.Sequence — DECLARES_METHOD → KillCamDataComponent.Sequence.removePauseReaction (Runtime class dictionary)
- KillCamDataComponent.Sequence — DECLARES_METHOD → KillCamDataComponent.Sequence.removeStartReaction (Runtime class dictionary)
- KillCamDataComponent.Sequence — DECLARES_METHOD → KillCamDataComponent.Sequence.removeStopReaction (Runtime class dictionary)
- KillCamDataComponent.Sequence — DECLARES_METHOD → KillCamDataComponent.Sequence.requestLayerChange (Runtime class dictionary)
- KillCamDataComponent.Sequence — DECLARES_METHOD → KillCamDataComponent.Sequence.requestLayerChangeByName (Runtime class dictionary)
- KillCamDataComponent.Sequence — DECLARES_METHOD → KillCamDataComponent.Sequence.requestTime (Runtime class dictionary)
- KillCamDataComponent.Sequence — DECLARES_METHOD → KillCamDataComponent.Sequence.start (Runtime class dictionary)
- KillCamDataComponent.Sequence — DECLARES_METHOD → KillCamDataComponent.Sequence.stop (Runtime class dictionary)
- KillCamDataComponent.Sequence — DECLARES_METHOD → KillCamDataComponent.Sequence.syncSubSequences (Runtime class dictionary)
- KillCamDataComponent.Sequence — DECLARES_PROPERTY → KillCamDataComponent.Sequence.activeLayerIdx (Runtime property descriptor)
- KillCamDataComponent.Sequence — DECLARES_PROPERTY → KillCamDataComponent.Sequence.activeLayerName (Runtime property descriptor)
- KillCamDataComponent.Sequence — DECLARES_PROPERTY → KillCamDataComponent.Sequence.duration (Runtime property descriptor)
- KillCamDataComponent.Sequence — DECLARES_PROPERTY → KillCamDataComponent.Sequence.layerNames (Runtime property descriptor)
- KillCamDataComponent.Sequence — DECLARES_PROPERTY → KillCamDataComponent.Sequence.speed (Runtime property descriptor)
- KillCamDataComponent.Sequence — DECLARES_PROPERTY → KillCamDataComponent.Sequence.state (Runtime property descriptor)
- KillCamDataComponent.Sequence — DECLARES_PROPERTY → KillCamDataComponent.Sequence.time (Runtime property descriptor)
- KillCamDataComponent.Sequence — DECLARES_PROPERTY → KillCamDataComponent.Sequence.transition (Runtime property descriptor)
- KillCamDataComponent.Sequence — INHERITS → CGF.IComponent (Runtime class __bases__)
- KillCamDataComponent.SimulatedVehicleType — INHERITS → __builtin__.object (Runtime class __bases__)
- KillCamDataComponent.StateSwitcherComponent — DECLARES_METHOD → KillCamDataComponent.StateSwitcherComponent.getState (Runtime class dictionary)
- KillCamDataComponent.StateSwitcherComponent — DECLARES_METHOD → KillCamDataComponent.StateSwitcherComponent.requestState (Runtime class dictionary)
- KillCamDataComponent.StateSwitcherComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- KillCamDataComponent.VehicleSequenceParamsAttachedComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- KillCamDataComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- KillCamDataComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- KillCamDataComponent — IMPORTS → CGF (Runtime module namespace reference)
- KillCamDataComponent — IMPORTS → Math (Runtime module namespace reference)
- KillCamDataComponent — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:56Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 55 relationships.
