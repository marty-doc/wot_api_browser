# InstantStatuses runtime API

- Module: InstantStatuses
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:37Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### InstantStatuses

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ProjectileHitsReceivedComponent", 
    "ShotsDoneComponent", 
    "StartContinuousBurstComponent", 
    "StopContinuousBurstComponent"
  ]
}

### InstantStatuses.ProjectileHitsReceivedComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "addNextDone"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### InstantStatuses.ProjectileHitsReceivedComponent.addNextDone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addNextDone(self: InstantStatuses.ProjectileHitsReceivedComponent) -> None


Attributes JSON:
{
  "owner_class": "InstantStatuses.ProjectileHitsReceivedComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addNextDone(self: InstantStatuses.ProjectileHitsReceivedComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### InstantStatuses.ShotsDoneComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "addNextDone"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### InstantStatuses.ShotsDoneComponent.addNextDone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addNextDone(self: InstantStatuses.ShotsDoneComponent) -> None


Attributes JSON:
{
  "owner_class": "InstantStatuses.ShotsDoneComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addNextDone(self: InstantStatuses.ShotsDoneComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### InstantStatuses.StartContinuousBurstComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "addNextDone"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### InstantStatuses.StartContinuousBurstComponent.addNextDone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addNextDone(self: InstantStatuses.StartContinuousBurstComponent) -> None


Attributes JSON:
{
  "owner_class": "InstantStatuses.StartContinuousBurstComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addNextDone(self: InstantStatuses.StartContinuousBurstComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### InstantStatuses.StopContinuousBurstComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "addNextDone"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### InstantStatuses.StopContinuousBurstComponent.addNextDone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addNextDone(self: InstantStatuses.StopContinuousBurstComponent) -> None


Attributes JSON:
{
  "owner_class": "InstantStatuses.StopContinuousBurstComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addNextDone(self: InstantStatuses.StopContinuousBurstComponent) -> None\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- InstantStatuses.ProjectileHitsReceivedComponent — DECLARES_METHOD → InstantStatuses.ProjectileHitsReceivedComponent.addNextDone (Runtime class dictionary)
- InstantStatuses.ProjectileHitsReceivedComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- InstantStatuses.ShotsDoneComponent — DECLARES_METHOD → InstantStatuses.ShotsDoneComponent.addNextDone (Runtime class dictionary)
- InstantStatuses.ShotsDoneComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- InstantStatuses.StartContinuousBurstComponent — DECLARES_METHOD → InstantStatuses.StartContinuousBurstComponent.addNextDone (Runtime class dictionary)
- InstantStatuses.StartContinuousBurstComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- InstantStatuses.StopContinuousBurstComponent — DECLARES_METHOD → InstantStatuses.StopContinuousBurstComponent.addNextDone (Runtime class dictionary)
- InstantStatuses.StopContinuousBurstComponent — INHERITS → CGF.IComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:37Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
