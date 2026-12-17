# SequenceNetworkSync runtime API

- Module: SequenceNetworkSync
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:07Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### SequenceNetworkSync

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "HAS_DEV_RESOURCES", 
    "ReplicableDynamicScriptComponent", 
    "Sequence", 
    "SequenceNetworkSync", 
    "SequenceNetworkSyncSystem", 
    "SequencePauseComponent", 
    "SequenceSnapshot", 
    "SequenceSnapshotComponent", 
    "_INT_STATE_PAUSED", 
    "_INT_STATE_RUNNING", 
    "_INT_STATE_STOPPED", 
    "_STATE_PAUSED", 
    "_STATE_RUNNING", 
    "_STATE_STOPPED", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "registerReplicableComponent"
  ]
}

### SequenceNetworkSync.ComponentProperty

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

### SequenceNetworkSync.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.ComponentProperty", 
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

### SequenceNetworkSync.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SequenceNetworkSync.ComponentProperty"
}

### SequenceNetworkSync.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SequenceNetworkSync.ComponentProperty"
}

### SequenceNetworkSync.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SequenceNetworkSync.ComponentProperty"
}

### SequenceNetworkSync.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SequenceNetworkSync.ComponentProperty"
}

### SequenceNetworkSync.HAS_DEV_RESOURCES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### SequenceNetworkSync.ReplicableDynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "cell", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.PyDynamicComponent"
  ]
}

### SequenceNetworkSync.Sequence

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

### SequenceNetworkSync.Sequence.activeLayerIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SequenceNetworkSync.Sequence"
}

### SequenceNetworkSync.Sequence.activeLayerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SequenceNetworkSync.Sequence"
}

### SequenceNetworkSync.Sequence.addPauseReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addPauseReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addPauseReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### SequenceNetworkSync.Sequence.addStartReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addStartReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addStartReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### SequenceNetworkSync.Sequence.addStopReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addStopReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addStopReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### SequenceNetworkSync.Sequence.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SequenceNetworkSync.Sequence"
}

### SequenceNetworkSync.Sequence.getDurationByLayerName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDurationByLayerName(self: GenericComponents.Sequence, arg0: unicode) -> Optional[float]


Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDurationByLayerName(self: GenericComponents.Sequence, arg0: unicode) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

### SequenceNetworkSync.Sequence.layerNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SequenceNetworkSync.Sequence"
}

### SequenceNetworkSync.Sequence.pause

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pause(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "pause(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### SequenceNetworkSync.Sequence.removePauseReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removePauseReaction(self: GenericComponents.Sequence, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removePauseReaction(self: GenericComponents.Sequence, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### SequenceNetworkSync.Sequence.removeStartReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeStartReaction(self: GenericComponents.Sequence, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeStartReaction(self: GenericComponents.Sequence, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### SequenceNetworkSync.Sequence.removeStopReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeStopReaction(self: GenericComponents.Sequence, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeStopReaction(self: GenericComponents.Sequence, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### SequenceNetworkSync.Sequence.requestLayerChange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestLayerChange(self: GenericComponents.Sequence, requestedLayerIdx: int, transitionTime: float = 0.0, keyType: GenericComponents.SequenceKeyType = SequenceKeyType.Linear) -> None


Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestLayerChange(self: GenericComponents.Sequence, requestedLayerIdx: int, transitionTime: float = 0.0, keyType: GenericComponents.SequenceKeyType = SequenceKeyType.Linear) -> None\n", 
    "kind": "native_callable"
  }
}

### SequenceNetworkSync.Sequence.requestLayerChangeByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestLayerChangeByName(self: GenericComponents.Sequence, layerName: unicode, transitionTime: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestLayerChangeByName(self: GenericComponents.Sequence, layerName: unicode, transitionTime: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### SequenceNetworkSync.Sequence.requestTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestTime(self: GenericComponents.Sequence, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestTime(self: GenericComponents.Sequence, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### SequenceNetworkSync.Sequence.speed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SequenceNetworkSync.Sequence"
}

### SequenceNetworkSync.Sequence.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

start(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "start(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### SequenceNetworkSync.Sequence.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SequenceNetworkSync.Sequence"
}

### SequenceNetworkSync.Sequence.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### SequenceNetworkSync.Sequence.syncSubSequences

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

syncSubSequences(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "syncSubSequences(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### SequenceNetworkSync.Sequence.time

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SequenceNetworkSync.Sequence"
}

### SequenceNetworkSync.Sequence.transition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SequenceNetworkSync.Sequence"
}

### SequenceNetworkSync.SequenceNetworkSync

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "actualTime", 
    "editorTitle", 
    "name", 
    "pause", 
    "requestLayerChange", 
    "requestTime", 
    "start", 
    "stop", 
    "timeCorrection"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### SequenceNetworkSync.SequenceNetworkSync.actualTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SequenceNetworkSync.SequenceNetworkSync"
}

### SequenceNetworkSync.SequenceNetworkSync.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SequenceNetworkSync.SequenceNetworkSync"
}

### SequenceNetworkSync.SequenceNetworkSync.pause

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.SequenceNetworkSync", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SequenceNetworkSync.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SequenceNetworkSync.SequenceNetworkSync.requestLayerChange

- Kind: method
- Signature: (self, layerIdx, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.SequenceNetworkSync", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layerIdx", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SequenceNetworkSync.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SequenceNetworkSync.SequenceNetworkSync.requestTime

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.SequenceNetworkSync", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SequenceNetworkSync.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SequenceNetworkSync.SequenceNetworkSync.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.SequenceNetworkSync", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SequenceNetworkSync.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SequenceNetworkSync.SequenceNetworkSync.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.SequenceNetworkSync", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SequenceNetworkSync.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SequenceNetworkSync.SequenceNetworkSyncSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "PauseActivated", 
    "PauseDeactivated", 
    "Reactions", 
    "SequenceActivated", 
    "SequenceDeactivated", 
    "SequenceSyncIterate", 
    "SnapshotActivated", 
    "SnapshotDeactivated", 
    "_SequenceNetworkSyncSystem__syncLayer", 
    "_SequenceNetworkSyncSystem__syncSequence", 
    "_SequenceNetworkSyncSystem__trySyncActiveLayerIdx", 
    "_SequenceNetworkSyncSystem__trySyncTransition", 
    "_SequenceNetworkSyncSystem__updateTime", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### SequenceNetworkSync.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__syncLayer

- Kind: method
- Signature: (sync, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.SequenceNetworkSyncSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sync", 
      "sequence"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SequenceNetworkSync.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SequenceNetworkSync.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__syncSequence

- Kind: method
- Signature: (sync, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.SequenceNetworkSyncSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sync", 
      "sequence"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SequenceNetworkSync.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SequenceNetworkSync.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__trySyncActiveLayerIdx

- Kind: method
- Signature: (sync, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.SequenceNetworkSyncSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sync", 
      "sequence"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SequenceNetworkSync.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SequenceNetworkSync.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__trySyncTransition

- Kind: method
- Signature: (sync, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.SequenceNetworkSyncSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sync", 
      "sequence"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SequenceNetworkSync.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SequenceNetworkSync.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__updateTime

- Kind: method
- Signature: (sync, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.SequenceNetworkSyncSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sync", 
      "sequence"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SequenceNetworkSync.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SequenceNetworkSync.SequenceNetworkSyncSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SequenceNetworkSync.SequenceNetworkSyncSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/SequenceNetworkSync.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SequenceNetworkSync.SequencePauseComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SequenceNetworkSync.SequenceSnapshot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### SequenceNetworkSync.SequenceSnapshotComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SequenceNetworkSync._INT_STATE_PAUSED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### SequenceNetworkSync._INT_STATE_RUNNING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### SequenceNetworkSync._INT_STATE_STOPPED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### SequenceNetworkSync._logger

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

### SequenceNetworkSync.registerReplicableComponent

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
    "first_line": 136, 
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

- SequenceNetworkSync.ComponentProperty — DECLARES_METHOD → SequenceNetworkSync.ComponentProperty.applyIndex (Runtime class dictionary)
- SequenceNetworkSync.ComponentProperty — DECLARES_PROPERTY → SequenceNetworkSync.ComponentProperty.index (Runtime property descriptor)
- SequenceNetworkSync.ComponentProperty — DECLARES_PROPERTY → SequenceNetworkSync.ComponentProperty.metadata (Runtime property descriptor)
- SequenceNetworkSync.ComponentProperty — DECLARES_PROPERTY → SequenceNetworkSync.ComponentProperty.name (Runtime property descriptor)
- SequenceNetworkSync.ComponentProperty — DECLARES_PROPERTY → SequenceNetworkSync.ComponentProperty.ownerName (Runtime property descriptor)
- SequenceNetworkSync.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- SequenceNetworkSync.ReplicableDynamicScriptComponent — INHERITS → __builtin__.PyDynamicComponent (Runtime class __bases__)
- SequenceNetworkSync.SequenceNetworkSyncSystem — DECLARES_METHOD → SequenceNetworkSync.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__syncLayer (Runtime class dictionary)
- SequenceNetworkSync.SequenceNetworkSyncSystem — DECLARES_METHOD → SequenceNetworkSync.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__syncSequence (Runtime class dictionary)
- SequenceNetworkSync.SequenceNetworkSyncSystem — DECLARES_METHOD → SequenceNetworkSync.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__trySyncActiveLayerIdx (Runtime class dictionary)
- SequenceNetworkSync.SequenceNetworkSyncSystem — DECLARES_METHOD → SequenceNetworkSync.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__trySyncTransition (Runtime class dictionary)
- SequenceNetworkSync.SequenceNetworkSyncSystem — DECLARES_METHOD → SequenceNetworkSync.SequenceNetworkSyncSystem._SequenceNetworkSyncSystem__updateTime (Runtime class dictionary)
- SequenceNetworkSync.SequenceNetworkSyncSystem — DECLARES_METHOD → SequenceNetworkSync.SequenceNetworkSyncSystem.update (Runtime class dictionary)
- SequenceNetworkSync.SequenceNetworkSyncSystem — INHERITS → CGF.System (Runtime class __bases__)
- SequenceNetworkSync.SequenceNetworkSync — DECLARES_METHOD → SequenceNetworkSync.SequenceNetworkSync.pause (Runtime class dictionary)
- SequenceNetworkSync.SequenceNetworkSync — DECLARES_METHOD → SequenceNetworkSync.SequenceNetworkSync.requestLayerChange (Runtime class dictionary)
- SequenceNetworkSync.SequenceNetworkSync — DECLARES_METHOD → SequenceNetworkSync.SequenceNetworkSync.requestTime (Runtime class dictionary)
- SequenceNetworkSync.SequenceNetworkSync — DECLARES_METHOD → SequenceNetworkSync.SequenceNetworkSync.start (Runtime class dictionary)
- SequenceNetworkSync.SequenceNetworkSync — DECLARES_METHOD → SequenceNetworkSync.SequenceNetworkSync.stop (Runtime class dictionary)
- SequenceNetworkSync.SequenceNetworkSync — DECLARES_PROPERTY → SequenceNetworkSync.SequenceNetworkSync.actualTime (Runtime property descriptor)
- SequenceNetworkSync.SequenceNetworkSync — DECLARES_PROPERTY → SequenceNetworkSync.SequenceNetworkSync.name (Runtime property descriptor)
- SequenceNetworkSync.SequenceNetworkSync — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SequenceNetworkSync.SequencePauseComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- SequenceNetworkSync.SequenceSnapshotComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- SequenceNetworkSync.SequenceSnapshot — INHERITS → __builtin__.object (Runtime class __bases__)
- SequenceNetworkSync.Sequence — DECLARES_METHOD → SequenceNetworkSync.Sequence.addPauseReaction (Runtime class dictionary)
- SequenceNetworkSync.Sequence — DECLARES_METHOD → SequenceNetworkSync.Sequence.addStartReaction (Runtime class dictionary)
- SequenceNetworkSync.Sequence — DECLARES_METHOD → SequenceNetworkSync.Sequence.addStopReaction (Runtime class dictionary)
- SequenceNetworkSync.Sequence — DECLARES_METHOD → SequenceNetworkSync.Sequence.getDurationByLayerName (Runtime class dictionary)
- SequenceNetworkSync.Sequence — DECLARES_METHOD → SequenceNetworkSync.Sequence.pause (Runtime class dictionary)
- SequenceNetworkSync.Sequence — DECLARES_METHOD → SequenceNetworkSync.Sequence.removePauseReaction (Runtime class dictionary)
- SequenceNetworkSync.Sequence — DECLARES_METHOD → SequenceNetworkSync.Sequence.removeStartReaction (Runtime class dictionary)
- SequenceNetworkSync.Sequence — DECLARES_METHOD → SequenceNetworkSync.Sequence.removeStopReaction (Runtime class dictionary)
- SequenceNetworkSync.Sequence — DECLARES_METHOD → SequenceNetworkSync.Sequence.requestLayerChange (Runtime class dictionary)
- SequenceNetworkSync.Sequence — DECLARES_METHOD → SequenceNetworkSync.Sequence.requestLayerChangeByName (Runtime class dictionary)
- SequenceNetworkSync.Sequence — DECLARES_METHOD → SequenceNetworkSync.Sequence.requestTime (Runtime class dictionary)
- SequenceNetworkSync.Sequence — DECLARES_METHOD → SequenceNetworkSync.Sequence.start (Runtime class dictionary)
- SequenceNetworkSync.Sequence — DECLARES_METHOD → SequenceNetworkSync.Sequence.stop (Runtime class dictionary)
- SequenceNetworkSync.Sequence — DECLARES_METHOD → SequenceNetworkSync.Sequence.syncSubSequences (Runtime class dictionary)
- SequenceNetworkSync.Sequence — DECLARES_PROPERTY → SequenceNetworkSync.Sequence.activeLayerIdx (Runtime property descriptor)
- SequenceNetworkSync.Sequence — DECLARES_PROPERTY → SequenceNetworkSync.Sequence.activeLayerName (Runtime property descriptor)
- SequenceNetworkSync.Sequence — DECLARES_PROPERTY → SequenceNetworkSync.Sequence.duration (Runtime property descriptor)
- SequenceNetworkSync.Sequence — DECLARES_PROPERTY → SequenceNetworkSync.Sequence.layerNames (Runtime property descriptor)
- SequenceNetworkSync.Sequence — DECLARES_PROPERTY → SequenceNetworkSync.Sequence.speed (Runtime property descriptor)
- SequenceNetworkSync.Sequence — DECLARES_PROPERTY → SequenceNetworkSync.Sequence.state (Runtime property descriptor)
- SequenceNetworkSync.Sequence — DECLARES_PROPERTY → SequenceNetworkSync.Sequence.time (Runtime property descriptor)
- SequenceNetworkSync.Sequence — DECLARES_PROPERTY → SequenceNetworkSync.Sequence.transition (Runtime property descriptor)
- SequenceNetworkSync.Sequence — INHERITS → CGF.IComponent (Runtime class __bases__)
- SequenceNetworkSync — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- SequenceNetworkSync — IMPORTS → BigWorld (Runtime module namespace reference)
- SequenceNetworkSync — IMPORTS → CGF (Runtime module namespace reference)
- SequenceNetworkSync — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:07Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 52 relationships.
