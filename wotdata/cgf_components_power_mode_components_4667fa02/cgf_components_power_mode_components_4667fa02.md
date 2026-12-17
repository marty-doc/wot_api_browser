# cgf_components.power_mode_components runtime API

- Module: cgf_components.power_mode_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:45Z
- Symbols: 69
- Resources: 0

## Runtime symbols

### cgf_components.power_mode_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "IS_CLIENT", 
    "PowerModeActiveProgressLayers", 
    "PowerModeController", 
    "PowerModeMechanicSystem", 
    "PowerModeRTPCComponent", 
    "Sequence", 
    "TankSoundObjectsIndexes", 
    "VehicleAudition", 
    "absolute_import", 
    "bisect", 
    "registerComponent"
  ]
}

### cgf_components.power_mode_components.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.power_mode_components.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.power_mode_components.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.ComponentProperty"
}

### cgf_components.power_mode_components.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.ComponentProperty"
}

### cgf_components.power_mode_components.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.power_mode_components.ComponentProperty"
}

### cgf_components.power_mode_components.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.power_mode_components.ComponentProperty"
}

### cgf_components.power_mode_components.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.power_mode_components.PowerModeActiveProgressLayers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "layerNamePattern", 
    "points", 
    "transitionTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.power_mode_components.PowerModeController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DEFAULT_MODE_STATE", 
    "_PowerModeController__updateMechanicState", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "getMechanicState", 
    "onDestroy", 
    "set_stateStatus", 
    "set_timeInfo", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### cgf_components.power_mode_components.PowerModeController._PowerModeController__updateMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.PowerModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/PowerModeController.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.power_mode_components.PowerModeController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.PowerModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/PowerModeController.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.power_mode_components.PowerModeController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.PowerModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/PowerModeController.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### cgf_components.power_mode_components.PowerModeController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.PowerModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/PowerModeController.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.power_mode_components.PowerModeController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.PowerModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/PowerModeController.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.power_mode_components.PowerModeController.set_stateStatus

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.PowerModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/PowerModeController.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.power_mode_components.PowerModeController.set_timeInfo

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.PowerModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/PowerModeController.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.power_mode_components.PowerModeController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.PowerModeController"
}

### cgf_components.power_mode_components.PowerModeController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.PowerModeController"
}

### cgf_components.power_mode_components.PowerModeMechanicSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "PowerModeControllerAccess", 
    "PowerModeProgressActivated", 
    "PowerModeProgressDectivated", 
    "PowerModeProgressIterate", 
    "PowerModeRTPCActivated", 
    "PowerModeRTPCDeactivated", 
    "PowerModeRTPCIterate", 
    "Reactions", 
    "VehicleAuditionAccess", 
    "_PowerModeMechanicSystem__getPowerModeActiveProgress", 
    "_PowerModeMechanicSystem__requestActiveProgressLayer", 
    "_PowerModeMechanicSystem__setEnginePowerMode", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.power_mode_components.PowerModeMechanicSystem._PowerModeMechanicSystem__getPowerModeActiveProgress

- Kind: method
- Signature: (cls, powerModeControllerGO, powerModeAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.PowerModeMechanicSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "powerModeControllerGO", 
      "powerModeAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/power_mode_components.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.power_mode_components.PowerModeMechanicSystem._PowerModeMechanicSystem__requestActiveProgressLayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.PowerModeMechanicSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "powerModeLayers", 
      "powerModeAccess", 
      "sequence", 
      "isInstantly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/cgf_components/power_mode_components.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.power_mode_components.PowerModeMechanicSystem._PowerModeMechanicSystem__setEnginePowerMode

- Kind: method
- Signature: (cls, powerModeRTPCComponent, powerModeAccess, auditionAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.PowerModeMechanicSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "powerModeRTPCComponent", 
      "powerModeAccess", 
      "auditionAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/power_mode_components.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.power_mode_components.PowerModeMechanicSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.PowerModeMechanicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/power_mode_components.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.power_mode_components.PowerModeMechanicSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.PowerModeMechanicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/power_mode_components.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.power_mode_components.PowerModeRTPCComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "RTPCName", 
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.power_mode_components.Sequence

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

### cgf_components.power_mode_components.Sequence.activeLayerIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

### cgf_components.power_mode_components.Sequence.activeLayerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

### cgf_components.power_mode_components.Sequence.addPauseReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addPauseReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addPauseReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.Sequence.addStartReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addStartReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addStartReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.Sequence.addStopReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addStopReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addStopReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.Sequence.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

### cgf_components.power_mode_components.Sequence.getDurationByLayerName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDurationByLayerName(self: GenericComponents.Sequence, arg0: unicode) -> Optional[float]


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDurationByLayerName(self: GenericComponents.Sequence, arg0: unicode) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.Sequence.layerNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

### cgf_components.power_mode_components.Sequence.pause

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pause(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "pause(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.Sequence.removePauseReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removePauseReaction(self: GenericComponents.Sequence, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removePauseReaction(self: GenericComponents.Sequence, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.Sequence.removeStartReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeStartReaction(self: GenericComponents.Sequence, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeStartReaction(self: GenericComponents.Sequence, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.Sequence.removeStopReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeStopReaction(self: GenericComponents.Sequence, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeStopReaction(self: GenericComponents.Sequence, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.Sequence.requestLayerChange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestLayerChange(self: GenericComponents.Sequence, requestedLayerIdx: int, transitionTime: float = 0.0, keyType: GenericComponents.SequenceKeyType = SequenceKeyType.Linear) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestLayerChange(self: GenericComponents.Sequence, requestedLayerIdx: int, transitionTime: float = 0.0, keyType: GenericComponents.SequenceKeyType = SequenceKeyType.Linear) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.Sequence.requestLayerChangeByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestLayerChangeByName(self: GenericComponents.Sequence, layerName: unicode, transitionTime: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestLayerChangeByName(self: GenericComponents.Sequence, layerName: unicode, transitionTime: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.Sequence.requestTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestTime(self: GenericComponents.Sequence, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestTime(self: GenericComponents.Sequence, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.Sequence.speed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

### cgf_components.power_mode_components.Sequence.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

start(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "start(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.Sequence.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

### cgf_components.power_mode_components.Sequence.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.Sequence.syncSubSequences

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

syncSubSequences(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "syncSubSequences(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.Sequence.time

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

### cgf_components.power_mode_components.Sequence.transition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.power_mode_components.Sequence"
}

### cgf_components.power_mode_components.TankSoundObjectsIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CHASSIS", 
    "COUNT", 
    "ENGINE", 
    "GUN", 
    "HIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.power_mode_components.VehicleAudition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "attachToModel", 
    "getSoundObject", 
    "initAdditionalEngineEvent", 
    "onCameraChanged", 
    "onChassisDestroy", 
    "onEngineDamageRisk", 
    "onEngineGearUp", 
    "onEngineStart", 
    "onSiegeStateChanged", 
    "setEffectMaterialsInfo", 
    "setIsInWaterInfo", 
    "setIsUnderwaterInfo", 
    "setSiegeSoundEvents", 
    "setSpeedInfo", 
    "setTracksInfo", 
    "setUpdatePeriod", 
    "setWeaponEnergy"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.power_mode_components.VehicleAudition.attachToModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

attachToModel(self: Vehicular.VehicleAudition, arg0: Compound.CompoundModel) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "attachToModel(self: Vehicular.VehicleAudition, arg0: Compound.CompoundModel) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.VehicleAudition.getSoundObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getSoundObject(self: Vehicular.VehicleAudition, arg0: int) -> BW::PySoundObject


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getSoundObject(self: Vehicular.VehicleAudition, arg0: int) -> BW::PySoundObject\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.VehicleAudition.initAdditionalEngineEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

initAdditionalEngineEvent(self: Vehicular.VehicleAudition, arg0: unicode, arg1: unicode) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "initAdditionalEngineEvent(self: Vehicular.VehicleAudition, arg0: unicode, arg1: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.VehicleAudition.onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onCameraChanged(self: Vehicular.VehicleAudition, arg0: unicode, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onCameraChanged(self: Vehicular.VehicleAudition, arg0: unicode, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.VehicleAudition.onChassisDestroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onChassisDestroy(self: Vehicular.VehicleAudition, arg0: Vector3, arg1: bool, arg2: int) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onChassisDestroy(self: Vehicular.VehicleAudition, arg0: Vector3, arg1: bool, arg2: int) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.VehicleAudition.onEngineDamageRisk

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onEngineDamageRisk(self: Vehicular.VehicleAudition, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onEngineDamageRisk(self: Vehicular.VehicleAudition, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.VehicleAudition.onEngineGearUp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onEngineGearUp(self: Vehicular.VehicleAudition) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onEngineGearUp(self: Vehicular.VehicleAudition) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.VehicleAudition.onEngineStart

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onEngineStart(self: Vehicular.VehicleAudition) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onEngineStart(self: Vehicular.VehicleAudition) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.VehicleAudition.onSiegeStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onSiegeStateChanged(self: Vehicular.VehicleAudition, arg0: VehicleSiegeMode) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onSiegeStateChanged(self: Vehicular.VehicleAudition, arg0: VehicleSiegeMode) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.VehicleAudition.setEffectMaterialsInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setEffectMaterialsInfo(self: Vehicular.VehicleAudition, arg0: ) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setEffectMaterialsInfo(self: Vehicular.VehicleAudition, arg0: ) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.VehicleAudition.setIsInWaterInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIsInWaterInfo(self: Vehicular.VehicleAudition, arg0: ) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIsInWaterInfo(self: Vehicular.VehicleAudition, arg0: ) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.VehicleAudition.setIsUnderwaterInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIsUnderwaterInfo(self: Vehicular.VehicleAudition, arg0: ) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIsUnderwaterInfo(self: Vehicular.VehicleAudition, arg0: ) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.VehicleAudition.setSiegeSoundEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setSiegeSoundEvents(self: Vehicular.VehicleAudition, arg0: bool, arg1: unicode, arg2: unicode) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setSiegeSoundEvents(self: Vehicular.VehicleAudition, arg0: bool, arg1: unicode, arg2: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.VehicleAudition.setSpeedInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setSpeedInfo(self: Vehicular.VehicleAudition, arg0: , arg1: ) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setSpeedInfo(self: Vehicular.VehicleAudition, arg0: , arg1: ) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.VehicleAudition.setTracksInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTracksInfo(self: Vehicular.VehicleAudition, arg0: , arg1: , arg2: , arg3: ) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTracksInfo(self: Vehicular.VehicleAudition, arg0: , arg1: , arg2: , arg3: ) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.VehicleAudition.setUpdatePeriod

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setUpdatePeriod(self: Vehicular.VehicleAudition, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setUpdatePeriod(self: Vehicular.VehicleAudition, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.VehicleAudition.setWeaponEnergy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setWeaponEnergy(self: Vehicular.VehicleAudition, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.power_mode_components.VehicleAudition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setWeaponEnergy(self: Vehicular.VehicleAudition, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.power_mode_components.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- cgf_components.power_mode_components.ComponentProperty — DECLARES_METHOD → cgf_components.power_mode_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.power_mode_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.power_mode_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components.power_mode_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.power_mode_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.power_mode_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.power_mode_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components.power_mode_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.power_mode_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.power_mode_components.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.power_mode_components.PowerModeActiveProgressLayers — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.power_mode_components.PowerModeController — DECLARES_METHOD → cgf_components.power_mode_components.PowerModeController._PowerModeController__updateMechanicState (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeController — DECLARES_METHOD → cgf_components.power_mode_components.PowerModeController._onAppearanceReady (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeController — DECLARES_METHOD → cgf_components.power_mode_components.PowerModeController._onComponentAppearanceUpdate (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeController — DECLARES_METHOD → cgf_components.power_mode_components.PowerModeController.getMechanicState (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeController — DECLARES_METHOD → cgf_components.power_mode_components.PowerModeController.onDestroy (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeController — DECLARES_METHOD → cgf_components.power_mode_components.PowerModeController.set_stateStatus (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeController — DECLARES_METHOD → cgf_components.power_mode_components.PowerModeController.set_timeInfo (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeController — DECLARES_PROPERTY → cgf_components.power_mode_components.PowerModeController.statesEvents (Runtime property descriptor)
- cgf_components.power_mode_components.PowerModeController — DECLARES_PROPERTY → cgf_components.power_mode_components.PowerModeController.vehicleMechanicKey (Runtime property descriptor)
- cgf_components.power_mode_components.PowerModeController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- cgf_components.power_mode_components.PowerModeController — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- cgf_components.power_mode_components.PowerModeController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- cgf_components.power_mode_components.PowerModeMechanicSystem — DECLARES_METHOD → cgf_components.power_mode_components.PowerModeMechanicSystem._PowerModeMechanicSystem__getPowerModeActiveProgress (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeMechanicSystem — DECLARES_METHOD → cgf_components.power_mode_components.PowerModeMechanicSystem._PowerModeMechanicSystem__requestActiveProgressLayer (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeMechanicSystem — DECLARES_METHOD → cgf_components.power_mode_components.PowerModeMechanicSystem._PowerModeMechanicSystem__setEnginePowerMode (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeMechanicSystem — DECLARES_METHOD → cgf_components.power_mode_components.PowerModeMechanicSystem.commonUpdate (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeMechanicSystem — DECLARES_METHOD → cgf_components.power_mode_components.PowerModeMechanicSystem.periodUpdate (Runtime class dictionary)
- cgf_components.power_mode_components.PowerModeMechanicSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.power_mode_components.PowerModeRTPCComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.power_mode_components.Sequence — DECLARES_METHOD → cgf_components.power_mode_components.Sequence.addPauseReaction (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence — DECLARES_METHOD → cgf_components.power_mode_components.Sequence.addStartReaction (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence — DECLARES_METHOD → cgf_components.power_mode_components.Sequence.addStopReaction (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence — DECLARES_METHOD → cgf_components.power_mode_components.Sequence.getDurationByLayerName (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence — DECLARES_METHOD → cgf_components.power_mode_components.Sequence.pause (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence — DECLARES_METHOD → cgf_components.power_mode_components.Sequence.removePauseReaction (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence — DECLARES_METHOD → cgf_components.power_mode_components.Sequence.removeStartReaction (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence — DECLARES_METHOD → cgf_components.power_mode_components.Sequence.removeStopReaction (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence — DECLARES_METHOD → cgf_components.power_mode_components.Sequence.requestLayerChange (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence — DECLARES_METHOD → cgf_components.power_mode_components.Sequence.requestLayerChangeByName (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence — DECLARES_METHOD → cgf_components.power_mode_components.Sequence.requestTime (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence — DECLARES_METHOD → cgf_components.power_mode_components.Sequence.start (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence — DECLARES_METHOD → cgf_components.power_mode_components.Sequence.stop (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence — DECLARES_METHOD → cgf_components.power_mode_components.Sequence.syncSubSequences (Runtime class dictionary)
- cgf_components.power_mode_components.Sequence — DECLARES_PROPERTY → cgf_components.power_mode_components.Sequence.activeLayerIdx (Runtime property descriptor)
- cgf_components.power_mode_components.Sequence — DECLARES_PROPERTY → cgf_components.power_mode_components.Sequence.activeLayerName (Runtime property descriptor)
- cgf_components.power_mode_components.Sequence — DECLARES_PROPERTY → cgf_components.power_mode_components.Sequence.duration (Runtime property descriptor)
- cgf_components.power_mode_components.Sequence — DECLARES_PROPERTY → cgf_components.power_mode_components.Sequence.layerNames (Runtime property descriptor)
- cgf_components.power_mode_components.Sequence — DECLARES_PROPERTY → cgf_components.power_mode_components.Sequence.speed (Runtime property descriptor)
- cgf_components.power_mode_components.Sequence — DECLARES_PROPERTY → cgf_components.power_mode_components.Sequence.state (Runtime property descriptor)
- cgf_components.power_mode_components.Sequence — DECLARES_PROPERTY → cgf_components.power_mode_components.Sequence.time (Runtime property descriptor)
- cgf_components.power_mode_components.Sequence — DECLARES_PROPERTY → cgf_components.power_mode_components.Sequence.transition (Runtime property descriptor)
- cgf_components.power_mode_components.Sequence — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.power_mode_components.TankSoundObjectsIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.power_mode_components.VehicleAudition — DECLARES_METHOD → cgf_components.power_mode_components.VehicleAudition.attachToModel (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition — DECLARES_METHOD → cgf_components.power_mode_components.VehicleAudition.getSoundObject (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition — DECLARES_METHOD → cgf_components.power_mode_components.VehicleAudition.initAdditionalEngineEvent (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition — DECLARES_METHOD → cgf_components.power_mode_components.VehicleAudition.onCameraChanged (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition — DECLARES_METHOD → cgf_components.power_mode_components.VehicleAudition.onChassisDestroy (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition — DECLARES_METHOD → cgf_components.power_mode_components.VehicleAudition.onEngineDamageRisk (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition — DECLARES_METHOD → cgf_components.power_mode_components.VehicleAudition.onEngineGearUp (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition — DECLARES_METHOD → cgf_components.power_mode_components.VehicleAudition.onEngineStart (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition — DECLARES_METHOD → cgf_components.power_mode_components.VehicleAudition.onSiegeStateChanged (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition — DECLARES_METHOD → cgf_components.power_mode_components.VehicleAudition.setEffectMaterialsInfo (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition — DECLARES_METHOD → cgf_components.power_mode_components.VehicleAudition.setIsInWaterInfo (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition — DECLARES_METHOD → cgf_components.power_mode_components.VehicleAudition.setIsUnderwaterInfo (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition — DECLARES_METHOD → cgf_components.power_mode_components.VehicleAudition.setSiegeSoundEvents (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition — DECLARES_METHOD → cgf_components.power_mode_components.VehicleAudition.setSpeedInfo (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition — DECLARES_METHOD → cgf_components.power_mode_components.VehicleAudition.setTracksInfo (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition — DECLARES_METHOD → cgf_components.power_mode_components.VehicleAudition.setUpdatePeriod (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition — DECLARES_METHOD → cgf_components.power_mode_components.VehicleAudition.setWeaponEnergy (Runtime class dictionary)
- cgf_components.power_mode_components.VehicleAudition — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.power_mode_components — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.power_mode_components — IMPORTS → bisect (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:45Z | runtime_introspection | Read-only REPL inventory: 69 symbols and 70 relationships.
