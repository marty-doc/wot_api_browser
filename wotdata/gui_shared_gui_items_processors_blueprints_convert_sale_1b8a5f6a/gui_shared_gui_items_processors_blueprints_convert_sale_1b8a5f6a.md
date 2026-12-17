# gui.shared.gui_items.processors.blueprints_convert_sale runtime API

- Module: gui.shared.gui_items.processors.blueprints_convert_sale
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:36Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.processors.blueprints_convert_sale

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BigWorld", 
    "ProcessExchangeBlueprintsProcessor", 
    "Processor", 
    "absolute_import"
  ]
}

### gui.shared.gui_items.processors.blueprints_convert_sale.ProcessExchangeBlueprintsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.blueprints_convert_sale.ProcessExchangeBlueprintsProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.ProcessExchangeBlueprintsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/blueprints_convert_sale.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "baseHandler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "code", 
      "callback", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plugin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plugins"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pluginType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.processors.blueprints_convert_sale.ProcessExchangeBlueprintsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.blueprints_convert_sale.ProcessExchangeBlueprintsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.ProcessExchangeBlueprintsProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.blueprints_convert_sale.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.blueprints_convert_sale.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.blueprints_convert_sale.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.blueprints_convert_sale.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.blueprints_convert_sale.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.blueprints_convert_sale.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.blueprints_convert_sale.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.blueprints_convert_sale.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.blueprints_convert_sale.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.blueprints_convert_sale.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.blueprints_convert_sale.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.blueprints_convert_sale.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.blueprints_convert_sale — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:36Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 16 relationships.
