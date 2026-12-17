# VOIP.VOIPHandler runtime API

- Module: VOIP.VOIPHandler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:19Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### VOIP.VOIPHandler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "MESSAGE_IDS", 
    "MSG_CAPTURE_DEVICES", 
    "MSG_LOG", 
    "MSG_LOGIN_STATE_CHANGE", 
    "MSG_MUTE_LOCAL_MIC", 
    "MSG_NETWORK_TEST", 
    "MSG_PARTICIPANT_ADDED", 
    "MSG_PARTICIPANT_REMOVED", 
    "MSG_PARTICIPANT_UPDATED", 
    "MSG_SESSION_ADDED", 
    "MSG_SESSION_REMOVED", 
    "MSG_SET_CAPTURE_DEVICE", 
    "MSG_SET_LOCAL_MIC_VOLUME", 
    "MSG_SET_LOCAL_SPEAKER_VOLUME", 
    "MSG_VOIP_DESTROYED", 
    "MSG_VOIP_INITED", 
    "VOIPHandler", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "noexcept"
  ]
}

### VOIP.VOIPHandler.MSG_CAPTURE_DEVICES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPHandler.MSG_LOG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPHandler.MSG_LOGIN_STATE_CHANGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPHandler.MSG_MUTE_LOCAL_MIC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPHandler.MSG_NETWORK_TEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPHandler.MSG_PARTICIPANT_ADDED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPHandler.MSG_PARTICIPANT_REMOVED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPHandler.MSG_PARTICIPANT_UPDATED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPHandler.MSG_SESSION_ADDED

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### VOIP.VOIPHandler.MSG_SESSION_REMOVED

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### VOIP.VOIPHandler.MSG_SET_CAPTURE_DEVICE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPHandler.MSG_SET_LOCAL_MIC_VOLUME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPHandler.MSG_SET_LOCAL_SPEAKER_VOLUME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPHandler.MSG_VOIP_DESTROYED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPHandler.MSG_VOIP_INITED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPHandler.VOIPHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "onCaptureDevicesArrived", 
    "onLog", 
    "onLoginStateChange", 
    "onMuteLocalMic", 
    "onNetworkTest", 
    "onParticipantAdded", 
    "onParticipantRemoved", 
    "onParticipantUpdated", 
    "onSessionAdded", 
    "onSessionRemoved", 
    "onSetCaptureDevice", 
    "onSetLocalMicVolume", 
    "onSetLocalSpeakerVolume", 
    "onVoipDestroyed", 
    "onVoipInited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VOIP.VOIPHandler.VOIPHandler.onCaptureDevicesArrived

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPHandler.VOIPHandler.onLog

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPHandler.VOIPHandler.onLoginStateChange

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPHandler.VOIPHandler.onMuteLocalMic

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPHandler.VOIPHandler.onNetworkTest

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPHandler.VOIPHandler.onParticipantAdded

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPHandler.VOIPHandler.onParticipantRemoved

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPHandler.VOIPHandler.onParticipantUpdated

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPHandler.VOIPHandler.onSessionAdded

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPHandler.VOIPHandler.onSessionRemoved

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPHandler.VOIPHandler.onSetCaptureDevice

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPHandler.VOIPHandler.onSetLocalMicVolume

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPHandler.VOIPHandler.onSetLocalSpeakerVolume

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPHandler.VOIPHandler.onVoipDestroyed

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPHandler.VOIPHandler.onVoipInited

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPHandler.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPHandler._logger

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

### VOIP.VOIPHandler.noexcept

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
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 51, 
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

- VOIP.VOIPHandler.VOIPHandler — DECLARES_METHOD → VOIP.VOIPHandler.VOIPHandler.onCaptureDevicesArrived (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler — DECLARES_METHOD → VOIP.VOIPHandler.VOIPHandler.onLog (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler — DECLARES_METHOD → VOIP.VOIPHandler.VOIPHandler.onLoginStateChange (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler — DECLARES_METHOD → VOIP.VOIPHandler.VOIPHandler.onMuteLocalMic (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler — DECLARES_METHOD → VOIP.VOIPHandler.VOIPHandler.onNetworkTest (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler — DECLARES_METHOD → VOIP.VOIPHandler.VOIPHandler.onParticipantAdded (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler — DECLARES_METHOD → VOIP.VOIPHandler.VOIPHandler.onParticipantRemoved (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler — DECLARES_METHOD → VOIP.VOIPHandler.VOIPHandler.onParticipantUpdated (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler — DECLARES_METHOD → VOIP.VOIPHandler.VOIPHandler.onSessionAdded (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler — DECLARES_METHOD → VOIP.VOIPHandler.VOIPHandler.onSessionRemoved (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler — DECLARES_METHOD → VOIP.VOIPHandler.VOIPHandler.onSetCaptureDevice (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler — DECLARES_METHOD → VOIP.VOIPHandler.VOIPHandler.onSetLocalMicVolume (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler — DECLARES_METHOD → VOIP.VOIPHandler.VOIPHandler.onSetLocalSpeakerVolume (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler — DECLARES_METHOD → VOIP.VOIPHandler.VOIPHandler.onVoipDestroyed (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler — DECLARES_METHOD → VOIP.VOIPHandler.VOIPHandler.onVoipInited (Runtime class dictionary)
- VOIP.VOIPHandler.VOIPHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- VOIP.VOIPHandler — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- VOIP.VOIPHandler — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:19Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 18 relationships.
