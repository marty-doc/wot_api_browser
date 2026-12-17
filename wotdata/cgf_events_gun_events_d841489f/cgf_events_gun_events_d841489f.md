# cgf_events.gun_events runtime API

- Module: cgf_events.gun_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:09Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### cgf_events.gun_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CGF", 
    "Vehicular", 
    "absolute_import", 
    "postVehicularContinuousBurstEvent", 
    "postVehicularFireRateChangedEvent", 
    "postVehicularMultiShotEvent", 
    "postVehicularSingleShotEvent", 
    "postVehicularVariablesChangedEvent", 
    "typing"
  ]
}

### cgf_events.gun_events.postVehicularContinuousBurstEvent

- Kind: function
- Signature: (spaceID, entityID, slotName, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "spaceID", 
      "entityID", 
      "slotName", 
      "active"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_events/gun_events.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_events.gun_events.postVehicularFireRateChangedEvent

- Kind: function
- Signature: (spaceID, entityID, slotName, shotsPerSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "spaceID", 
      "entityID", 
      "slotName", 
      "shotsPerSec"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_events/gun_events.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_events.gun_events.postVehicularMultiShotEvent

- Kind: function
- Signature: (spaceID, entityID, slotName, gunIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "spaceID", 
      "entityID", 
      "slotName", 
      "gunIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_events/gun_events.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_events.gun_events.postVehicularSingleShotEvent

- Kind: function
- Signature: (spaceID, entityID, slotName, gunID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "spaceID", 
      "entityID", 
      "slotName", 
      "gunID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_events/gun_events.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_events.gun_events.postVehicularVariablesChangedEvent

- Kind: function
- Signature: (spaceID, entityID, slotName, varValueMap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "spaceID", 
      "entityID", 
      "slotName", 
      "varValueMap"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_events/gun_events.py", 
    "first_line": 45, 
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

- cgf_events.gun_events — IMPORTS → CGF (Runtime module namespace reference)
- cgf_events.gun_events — IMPORTS → Vehicular (Runtime module namespace reference)
- cgf_events.gun_events — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:09Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 3 relationships.
