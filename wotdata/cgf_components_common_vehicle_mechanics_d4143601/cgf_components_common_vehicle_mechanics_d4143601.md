# cgf_components_common.vehicle_mechanics runtime API

- Module: cgf_components_common.vehicle_mechanics
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:18Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### cgf_components_common.vehicle_mechanics

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CrestMovingSequenceParamsComponent", 
    "StationaryReloadSequenceParamsComponent", 
    "absolute_import", 
    "crest_moving_sequence_params_component", 
    "staged_jet_boosters", 
    "stationary_reload_sequence_params_component"
  ]
}

### cgf_components_common.vehicle_mechanics.CrestMovingSequenceParamsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "sequence0PosLayer", 
    "sequence1PosLayer", 
    "sequence2PosLayer", 
    "sequence3PosLayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.vehicle_mechanics.StationaryReloadSequenceParamsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "sequenceFinishingLayer", 
    "sequencePreparingLayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_components_common.vehicle_mechanics.CrestMovingSequenceParamsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.vehicle_mechanics.StationaryReloadSequenceParamsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.vehicle_mechanics — IMPORTS → cgf_components_common.vehicle_mechanics.crest_moving_sequence_params_component (Runtime module namespace reference)
- cgf_components_common.vehicle_mechanics — IMPORTS → cgf_components_common.vehicle_mechanics.staged_jet_boosters (Runtime module namespace reference)
- cgf_components_common.vehicle_mechanics — IMPORTS → cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:30Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 5 relationships.
