# gui.Scaleform.framework.entities.DAAPIEntity runtime API

- Module: gui.Scaleform.framework.entities.DAAPIEntity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:20Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.entities.DAAPIEntity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DAAPIEntity", 
    "EventSystemEntity", 
    "absolute_import"
  ]
}

### gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_isDAAPIInited", 
    "flashObject", 
    "turnDAAPIoff", 
    "turnDAAPIon"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity._isDAAPIInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIEntity.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity.flashObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity"
}

### gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity.turnDAAPIoff

- Kind: method
- Signature: (self, isScriptSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isScriptSet"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIEntity.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity.turnDAAPIon

- Kind: method
- Signature: (self, setScript, movieClip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "setScript", 
      "movieClip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIEntity.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addListener", 
    "addRestriction", 
    "fireEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity"
  ]
}

### gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity.addListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventType", 
      "handler", 
      "scope", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity.addRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventType", 
      "restriction", 
      "scope", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity.fireEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "handler", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity.removeRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "restriction", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 21, 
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

- gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity._isDAAPIInited (Runtime class dictionary)
- gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity.turnDAAPIoff (Runtime class dictionary)
- gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity.turnDAAPIon (Runtime class dictionary)
- gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity — DECLARES_PROPERTY → gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity.flashObject (Runtime property descriptor)
- gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity.addListener (Runtime class dictionary)
- gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity.addRestriction (Runtime class dictionary)
- gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity.fireEvent (Runtime class dictionary)
- gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity.removeListener (Runtime class dictionary)
- gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity.removeRestriction (Runtime class dictionary)
- gui.Scaleform.framework.entities.DAAPIEntity.EventSystemEntity — INHERITS → gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:20Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
