# tutorial.gui.impl runtime API

- Module: tutorial.gui.impl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:48Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### tutorial.gui.impl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "WulfGuiImpl", 
    "absolute_import", 
    "effects", 
    "gui_impl"
  ]
}

### tutorial.gui.impl.WulfGuiImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_FORCE_PROXIED_TRIGGERS", 
    "_PROXIED_TRIGGERS", 
    "_SUPPORTED_EFFECTS", 
    "_SUPPORTED_TRIGGERS", 
    "_WulfGuiImpl__onComponentDisposed", 
    "_WulfGuiImpl__onComponentFound", 
    "_WulfGuiImpl__onEffectCompleted", 
    "_WulfGuiImpl__onTriggerActivated", 
    "clear", 
    "fini", 
    "hideEffect", 
    "isInited", 
    "setCriteria", 
    "setDescriptions", 
    "setSystemEnabled", 
    "setTriggers", 
    "setViewCriteria", 
    "showEffect", 
    "supportedViewTypes"
  ], 
  "bases": [
    "tutorial.gui.IGuiImpl"
  ]
}

### tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onComponentDisposed

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onComponentFound

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onEffectCompleted

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onTriggerActivated

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tutorial.gui.impl.WulfGuiImpl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.WulfGuiImpl.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.WulfGuiImpl.hideEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "componentID", 
      "viewID", 
      "effectType", 
      "effectBuilder"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.WulfGuiImpl.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.WulfGuiImpl.setCriteria

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.WulfGuiImpl.setDescriptions

- Kind: method
- Signature: (self, descriptions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.WulfGuiImpl.setSystemEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.WulfGuiImpl.setTriggers

- Kind: method
- Signature: (self, componentID, triggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "triggers"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.WulfGuiImpl.setViewCriteria

- Kind: method
- Signature: (self, componentID, viewUniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "viewUniqueName"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.WulfGuiImpl.showEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "componentID", 
      "viewID", 
      "effectType", 
      "effectData", 
      "effectBuilder"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.impl.WulfGuiImpl.supportedViewTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/impl/gui_impl.py", 
    "first_line": 215, 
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

- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onComponentDisposed (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onComponentFound (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onEffectCompleted (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onTriggerActivated (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.clear (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.fini (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.hideEffect (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.isInited (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.setCriteria (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.setDescriptions (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.setSystemEnabled (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.setTriggers (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.setViewCriteria (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.showEffect (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.supportedViewTypes (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — INHERITS → tutorial.gui.IGuiImpl (Runtime class __bases__)
- tutorial.gui.impl — IMPORTS → tutorial.gui.impl.effects (Runtime module namespace reference)
- tutorial.gui.impl — IMPORTS → tutorial.gui.impl.gui_impl (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:48Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 18 relationships.
