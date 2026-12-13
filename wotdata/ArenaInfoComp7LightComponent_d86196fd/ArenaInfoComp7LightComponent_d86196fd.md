# ArenaInfoComp7LightComponent runtime API

- Module: ArenaInfoComp7LightComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:11Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### ArenaInfoComp7LightComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ArenaInfoComp7BaseComponent", 
    "ArenaInfoComp7LightComponent", 
    "absolute_import"
  ]
}

### ArenaInfoComp7LightComponent.ArenaInfoComp7BaseComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### ArenaInfoComp7LightComponent.ArenaInfoComp7LightComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "ArenaInfoComp7BaseComponent.ArenaInfoComp7BaseComponent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ArenaInfoComp7LightComponent.ArenaInfoComp7BaseComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- ArenaInfoComp7LightComponent.ArenaInfoComp7LightComponent — INHERITS → ArenaInfoComp7BaseComponent.ArenaInfoComp7BaseComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:30Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
