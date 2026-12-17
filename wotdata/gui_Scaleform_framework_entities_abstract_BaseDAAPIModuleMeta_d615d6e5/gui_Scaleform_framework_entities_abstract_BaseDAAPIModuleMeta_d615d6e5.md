# gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta runtime API

- Module: gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:02Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseDAAPIModuleMeta", 
    "DAAPIEntity"
  ]
}

### gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_disposeS", 
    "as_populateS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity"
  ]
}

### gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta.as_disposeS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/BaseDAAPIModuleMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta.as_populateS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/BaseDAAPIModuleMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity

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

### gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity._isDAAPIInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity", 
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

### gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity.flashObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity"
}

### gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity.turnDAAPIoff

- Kind: method
- Signature: (self, isScriptSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity", 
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

### gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity.turnDAAPIon

- Kind: method
- Signature: (self, setScript, movieClip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta.as_disposeS (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta.as_populateS (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta — INHERITS → gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity (Runtime class __bases__)
- gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity._isDAAPIInited (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity.turnDAAPIoff (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity.turnDAAPIon (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity — DECLARES_PROPERTY → gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity.flashObject (Runtime property descriptor)
- gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.DAAPIEntity — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:02Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
