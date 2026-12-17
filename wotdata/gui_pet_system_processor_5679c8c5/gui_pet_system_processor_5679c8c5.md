# gui.pet_system.processor runtime API

- Module: gui.pet_system.processor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:13Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.pet_system.processor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BigWorld", 
    "FirstClickSynergyProcessor", 
    "PetEventOpenProcessor", 
    "PetPurchaseProcessor", 
    "PetSystemProcessor", 
    "Processor", 
    "R", 
    "SelectActivePetProcessor", 
    "SelectPetActiveBonusProcessor", 
    "SelectPetNameProcessor", 
    "SelectPetStateProcessor", 
    "SystemMessages", 
    "_logger", 
    "backport", 
    "logging"
  ]
}

### gui.pet_system.processor.FirstClickSynergyProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

### gui.pet_system.processor.FirstClickSynergyProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.processor.FirstClickSynergyProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/processor.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.processor.PetEventOpenProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

### gui.pet_system.processor.PetEventOpenProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.processor.PetEventOpenProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/processor.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.processor.PetPurchaseProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

### gui.pet_system.processor.PetPurchaseProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.processor.PetPurchaseProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/processor.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.processor.PetSystemProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_errorHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.pet_system.processor.PetSystemProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.processor.PetSystemProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/processor.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.processor.Processor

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

### gui.pet_system.processor.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.processor.Processor", 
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

### gui.pet_system.processor.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.processor.Processor", 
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

### gui.pet_system.processor.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.processor.Processor", 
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

### gui.pet_system.processor.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.processor.Processor", 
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

### gui.pet_system.processor.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.processor.Processor", 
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

### gui.pet_system.processor.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.processor.Processor", 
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

### gui.pet_system.processor.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.processor.Processor", 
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

### gui.pet_system.processor.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.processor.Processor", 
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

### gui.pet_system.processor.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.processor.Processor", 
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

### gui.pet_system.processor.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.processor.Processor", 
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

### gui.pet_system.processor.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.processor.Processor", 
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

### gui.pet_system.processor.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.processor.Processor", 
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

### gui.pet_system.processor.SelectActivePetProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

### gui.pet_system.processor.SelectActivePetProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.processor.SelectActivePetProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/processor.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.processor.SelectPetActiveBonusProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

### gui.pet_system.processor.SelectPetActiveBonusProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.processor.SelectPetActiveBonusProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/processor.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.processor.SelectPetNameProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

### gui.pet_system.processor.SelectPetNameProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.processor.SelectPetNameProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/processor.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.processor.SelectPetStateProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

### gui.pet_system.processor.SelectPetStateProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.processor.SelectPetStateProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/processor.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.processor._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.pet_system.processor.FirstClickSynergyProcessor — DECLARES_METHOD → gui.pet_system.processor.FirstClickSynergyProcessor._request (Runtime class dictionary)
- gui.pet_system.processor.FirstClickSynergyProcessor — INHERITS → gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.pet_system.processor.PetEventOpenProcessor — DECLARES_METHOD → gui.pet_system.processor.PetEventOpenProcessor._request (Runtime class dictionary)
- gui.pet_system.processor.PetEventOpenProcessor — INHERITS → gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.pet_system.processor.PetPurchaseProcessor — DECLARES_METHOD → gui.pet_system.processor.PetPurchaseProcessor._request (Runtime class dictionary)
- gui.pet_system.processor.PetPurchaseProcessor — INHERITS → gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.pet_system.processor.PetSystemProcessor — DECLARES_METHOD → gui.pet_system.processor.PetSystemProcessor._errorHandler (Runtime class dictionary)
- gui.pet_system.processor.PetSystemProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.pet_system.processor.Processor — DECLARES_METHOD → gui.pet_system.processor.Processor._Processor__confirm (Runtime class dictionary)
- gui.pet_system.processor.Processor — DECLARES_METHOD → gui.pet_system.processor.Processor._Processor__validate (Runtime class dictionary)
- gui.pet_system.processor.Processor — DECLARES_METHOD → gui.pet_system.processor.Processor._errorHandler (Runtime class dictionary)
- gui.pet_system.processor.Processor — DECLARES_METHOD → gui.pet_system.processor.Processor._getResCodeHandler (Runtime class dictionary)
- gui.pet_system.processor.Processor — DECLARES_METHOD → gui.pet_system.processor.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.pet_system.processor.Processor — DECLARES_METHOD → gui.pet_system.processor.Processor._request (Runtime class dictionary)
- gui.pet_system.processor.Processor — DECLARES_METHOD → gui.pet_system.processor.Processor._response (Runtime class dictionary)
- gui.pet_system.processor.Processor — DECLARES_METHOD → gui.pet_system.processor.Processor._successHandler (Runtime class dictionary)
- gui.pet_system.processor.Processor — DECLARES_METHOD → gui.pet_system.processor.Processor.addPlugin (Runtime class dictionary)
- gui.pet_system.processor.Processor — DECLARES_METHOD → gui.pet_system.processor.Processor.addPlugins (Runtime class dictionary)
- gui.pet_system.processor.Processor — DECLARES_METHOD → gui.pet_system.processor.Processor.getPluginsByType (Runtime class dictionary)
- gui.pet_system.processor.Processor — DECLARES_METHOD → gui.pet_system.processor.Processor.request (Runtime class dictionary)
- gui.pet_system.processor.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.processor.SelectActivePetProcessor — DECLARES_METHOD → gui.pet_system.processor.SelectActivePetProcessor._request (Runtime class dictionary)
- gui.pet_system.processor.SelectActivePetProcessor — INHERITS → gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.pet_system.processor.SelectPetActiveBonusProcessor — DECLARES_METHOD → gui.pet_system.processor.SelectPetActiveBonusProcessor._request (Runtime class dictionary)
- gui.pet_system.processor.SelectPetActiveBonusProcessor — INHERITS → gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.pet_system.processor.SelectPetNameProcessor — DECLARES_METHOD → gui.pet_system.processor.SelectPetNameProcessor._request (Runtime class dictionary)
- gui.pet_system.processor.SelectPetNameProcessor — INHERITS → gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.pet_system.processor.SelectPetStateProcessor — DECLARES_METHOD → gui.pet_system.processor.SelectPetStateProcessor._request (Runtime class dictionary)
- gui.pet_system.processor.SelectPetStateProcessor — INHERITS → gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.pet_system.processor — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.pet_system.processor — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.pet_system.processor — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.pet_system.processor — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.pet_system.processor — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:13Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 34 relationships.
