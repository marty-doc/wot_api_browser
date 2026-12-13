# cgf_events.gun_events runtime API

- Module: cgf_events.gun_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:19Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### cgf_events.gun_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "callable": true
}

### cgf_events.gun_events.postVehicularFireRateChangedEvent

- Kind: function
- Signature: (spaceID, entityID, slotName, shotsPerSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### cgf_events.gun_events.postVehicularMultiShotEvent

- Kind: function
- Signature: (spaceID, entityID, slotName, gunIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### cgf_events.gun_events.postVehicularSingleShotEvent

- Kind: function
- Signature: (spaceID, entityID, slotName, gunID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### cgf_events.gun_events.postVehicularVariablesChangedEvent

- Kind: function
- Signature: (spaceID, entityID, slotName, varValueMap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-12T22:38:30Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 3 relationships.
