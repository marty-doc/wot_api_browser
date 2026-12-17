# helpers.platform.base runtime API

- Module: helpers.platform.base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:47Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### helpers.platform.base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BasePublishPlatform", 
    "Event", 
    "EventManager", 
    "IPublishPlatform", 
    "absolute_import"
  ]
}

### helpers.platform.base.BasePublishPlatform

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BasePublishPlatform__eventMgr", 
    "fini", 
    "init", 
    "isConnected", 
    "isInited", 
    "onOverlay", 
    "onPayment"
  ], 
  "bases": [
    "skeletons.helpers.platform.IPublishPlatform"
  ]
}

### helpers.platform.base.BasePublishPlatform.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.base.BasePublishPlatform", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/platform/base.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.platform.base.BasePublishPlatform.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.base.BasePublishPlatform", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/platform/base.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.platform.base.BasePublishPlatform.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.base.BasePublishPlatform", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/platform/base.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.platform.base.BasePublishPlatform.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.base.BasePublishPlatform", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/platform/base.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.platform.base.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### helpers.platform.base.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.base.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.platform.base.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.platform.base.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.base.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.platform.base.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.platform.base.EventManager"
}

### helpers.platform.base.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.base.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.platform.base.IPublishPlatform

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "fini", 
    "init", 
    "isConnected", 
    "isInited", 
    "onOverlay", 
    "onPayment"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.platform.base.IPublishPlatform.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.base.IPublishPlatform", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/platform.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.platform.base.IPublishPlatform.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.base.IPublishPlatform", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/platform.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.platform.base.IPublishPlatform.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.base.IPublishPlatform", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/platform.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.platform.base.IPublishPlatform.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.platform.base.IPublishPlatform", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/platform.py", 
    "first_line": 37, 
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

- helpers.platform.base.BasePublishPlatform — DECLARES_METHOD → helpers.platform.base.BasePublishPlatform.fini (Runtime class dictionary)
- helpers.platform.base.BasePublishPlatform — DECLARES_METHOD → helpers.platform.base.BasePublishPlatform.init (Runtime class dictionary)
- helpers.platform.base.BasePublishPlatform — DECLARES_METHOD → helpers.platform.base.BasePublishPlatform.isConnected (Runtime class dictionary)
- helpers.platform.base.BasePublishPlatform — DECLARES_METHOD → helpers.platform.base.BasePublishPlatform.isInited (Runtime class dictionary)
- helpers.platform.base.BasePublishPlatform — INHERITS → skeletons.helpers.platform.IPublishPlatform (Runtime class __bases__)
- helpers.platform.base.EventManager — DECLARES_METHOD → helpers.platform.base.EventManager.clear (Runtime class dictionary)
- helpers.platform.base.EventManager — DECLARES_METHOD → helpers.platform.base.EventManager.register (Runtime class dictionary)
- helpers.platform.base.EventManager — DECLARES_PROPERTY → helpers.platform.base.EventManager.hasAnyListener (Runtime property descriptor)
- helpers.platform.base.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.platform.base.Event — DECLARES_METHOD → helpers.platform.base.Event.clear (Runtime class dictionary)
- helpers.platform.base.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- helpers.platform.base.IPublishPlatform — DECLARES_METHOD → helpers.platform.base.IPublishPlatform.fini (Runtime class dictionary)
- helpers.platform.base.IPublishPlatform — DECLARES_METHOD → helpers.platform.base.IPublishPlatform.init (Runtime class dictionary)
- helpers.platform.base.IPublishPlatform — DECLARES_METHOD → helpers.platform.base.IPublishPlatform.isConnected (Runtime class dictionary)
- helpers.platform.base.IPublishPlatform — DECLARES_METHOD → helpers.platform.base.IPublishPlatform.isInited (Runtime class dictionary)
- helpers.platform.base.IPublishPlatform — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:47Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 16 relationships.
