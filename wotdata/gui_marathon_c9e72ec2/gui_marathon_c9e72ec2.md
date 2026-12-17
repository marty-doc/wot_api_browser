# gui.marathon runtime API

- Module: gui.marathon
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:50Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.marathon

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ExampleMarathon", 
    "example_marathon", 
    "marathon_constants", 
    "marathon_event", 
    "marathon_event_container", 
    "marathon_event_controller", 
    "marathon_header_tooltips", 
    "marathon_resource_manager"
  ]
}

### gui.marathon.ExampleMarathon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_override"
  ], 
  "bases": [
    "gui.marathon.marathon_event_container.MarathonEventContainer"
  ]
}

### gui.marathon.ExampleMarathon._override

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.ExampleMarathon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/marathon/example_marathon.py", 
    "first_line": 57, 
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

- gui.marathon.ExampleMarathon — DECLARES_METHOD → gui.marathon.ExampleMarathon._override (Runtime class dictionary)
- gui.marathon.ExampleMarathon — INHERITS → gui.marathon.marathon_event_container.MarathonEventContainer (Runtime class __bases__)
- gui.marathon — IMPORTS → gui.marathon.example_marathon (Runtime module namespace reference)
- gui.marathon — IMPORTS → gui.marathon.marathon_constants (Runtime module namespace reference)
- gui.marathon — IMPORTS → gui.marathon.marathon_event (Runtime module namespace reference)
- gui.marathon — IMPORTS → gui.marathon.marathon_event_container (Runtime module namespace reference)
- gui.marathon — IMPORTS → gui.marathon.marathon_event_controller (Runtime module namespace reference)
- gui.marathon — IMPORTS → gui.marathon.marathon_header_tooltips (Runtime module namespace reference)
- gui.marathon — IMPORTS → gui.marathon.marathon_resource_manager (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:50Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 9 relationships.
