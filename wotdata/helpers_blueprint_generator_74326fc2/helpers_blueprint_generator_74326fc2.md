# helpers.blueprint_generator runtime API

- Module: helpers.blueprint_generator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:12Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### helpers.blueprint_generator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BigWorld", 
    "BlueprintGenerator", 
    "ITEM_TYPES", 
    "Math", 
    "ModelsSetParams", 
    "ResMgr", 
    "_BLUEPRINT_BG_TEXTURE", 
    "_BLUEPRINT_DEFAULT_LAYOUT", 
    "_BLUEPRINT_LAYOUTS_PATH", 
    "_BLUEPRINT_TEXTURE_PATH", 
    "_BpLayout", 
    "_BpProjections", 
    "_logger", 
    "absolute_import", 
    "g_blueprintGenerator", 
    "logging", 
    "ma", 
    "makeCallbackWeak", 
    "namedtuple", 
    "parseIntCompactDescr", 
    "typing", 
    "vehicles"
  ]
}

### helpers.blueprint_generator.BlueprintGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BlueprintGenerator__getTexturePath", 
    "_BlueprintGenerator__getVehicleDescr", 
    "_BlueprintGenerator__loadVehicleCompound", 
    "_BlueprintGenerator__onResourcesLoaded", 
    "_BlueprintGenerator__readConfig", 
    "cancel", 
    "fini", 
    "generate", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.blueprint_generator.BlueprintGenerator._BlueprintGenerator__getTexturePath

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.blueprint_generator.BlueprintGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/blueprint_generator.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.blueprint_generator.BlueprintGenerator._BlueprintGenerator__getVehicleDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.blueprint_generator.BlueprintGenerator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/helpers/blueprint_generator.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.blueprint_generator.BlueprintGenerator._BlueprintGenerator__loadVehicleCompound

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.blueprint_generator.BlueprintGenerator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/blueprint_generator.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.blueprint_generator.BlueprintGenerator._BlueprintGenerator__onResourcesLoaded

- Kind: method
- Signature: (self, vehicleName, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.blueprint_generator.BlueprintGenerator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleName", 
      "resourceRefs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/blueprint_generator.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.blueprint_generator.BlueprintGenerator._BlueprintGenerator__readConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.blueprint_generator.BlueprintGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/blueprint_generator.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.blueprint_generator.BlueprintGenerator.cancel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.blueprint_generator.BlueprintGenerator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/helpers/blueprint_generator.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.blueprint_generator.BlueprintGenerator.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.blueprint_generator.BlueprintGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/blueprint_generator.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.blueprint_generator.BlueprintGenerator.generate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.blueprint_generator.BlueprintGenerator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vehicleName", 
      "clear"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/helpers/blueprint_generator.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.blueprint_generator.BlueprintGenerator.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.blueprint_generator.BlueprintGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/blueprint_generator.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.blueprint_generator.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### helpers.blueprint_generator.ModelsSetParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ModelsSetParams(skin, state, attachments)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attachments", 
    "skin", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.blueprint_generator.ModelsSetParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.blueprint_generator.ModelsSetParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.blueprint_generator.ModelsSetParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ModelsSetParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "helpers.blueprint_generator.ModelsSetParams", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.blueprint_generator.ModelsSetParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ModelsSetParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "helpers.blueprint_generator.ModelsSetParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### helpers.blueprint_generator.ModelsSetParams.attachments

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.blueprint_generator.ModelsSetParams"
}

### helpers.blueprint_generator.ModelsSetParams.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.blueprint_generator.ModelsSetParams"
}

### helpers.blueprint_generator.ModelsSetParams.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.blueprint_generator.ModelsSetParams"
}

### helpers.blueprint_generator._BLUEPRINT_BG_TEXTURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.blueprint_generator._BLUEPRINT_DEFAULT_LAYOUT

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "projections", 
      "type": "helpers.blueprint_generator.BpProjections"
    }, 
    {
      "name": "lodIdx", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "helpers.blueprint_generator.BpLayout"
}

### helpers.blueprint_generator._BLUEPRINT_LAYOUTS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.blueprint_generator._BLUEPRINT_TEXTURE_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.blueprint_generator._BpLayout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BpLayout(projections, lodIdx)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "lodIdx", 
    "projections"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.blueprint_generator._BpLayout._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.blueprint_generator._BpLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.blueprint_generator._BpLayout._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BpLayout object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "helpers.blueprint_generator._BpLayout", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.blueprint_generator._BpLayout._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BpLayout object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "helpers.blueprint_generator._BpLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### helpers.blueprint_generator._BpLayout.lodIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.blueprint_generator._BpLayout"
}

### helpers.blueprint_generator._BpLayout.projections

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.blueprint_generator._BpLayout"
}

### helpers.blueprint_generator._BpProjections

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BpProjections(front, left, top, isometric)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "front", 
    "isometric", 
    "left", 
    "top"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.blueprint_generator._BpProjections._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.blueprint_generator._BpProjections", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.blueprint_generator._BpProjections._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BpProjections object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "helpers.blueprint_generator._BpProjections", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.blueprint_generator._BpProjections._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BpProjections object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "helpers.blueprint_generator._BpProjections", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### helpers.blueprint_generator._BpProjections.front

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.blueprint_generator._BpProjections"
}

### helpers.blueprint_generator._BpProjections.isometric

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.blueprint_generator._BpProjections"
}

### helpers.blueprint_generator._BpProjections.left

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.blueprint_generator._BpProjections"
}

### helpers.blueprint_generator._BpProjections.top

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.blueprint_generator._BpProjections"
}

### helpers.blueprint_generator._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### helpers.blueprint_generator.g_blueprintGenerator

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "_BlueprintGenerator__pendingCompound", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "_BlueprintGenerator__cachedCompound", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_BlueprintGenerator__layouts", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_BlueprintGenerator__inProgress", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "helpers.blueprint_generator.BlueprintGenerator"
}

### helpers.blueprint_generator.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callback"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/stricted_loading.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### helpers.blueprint_generator.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### helpers.blueprint_generator.parseIntCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 425, 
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

- helpers.blueprint_generator.BlueprintGenerator — DECLARES_METHOD → helpers.blueprint_generator.BlueprintGenerator._BlueprintGenerator__getTexturePath (Runtime class dictionary)
- helpers.blueprint_generator.BlueprintGenerator — DECLARES_METHOD → helpers.blueprint_generator.BlueprintGenerator._BlueprintGenerator__getVehicleDescr (Runtime class dictionary)
- helpers.blueprint_generator.BlueprintGenerator — DECLARES_METHOD → helpers.blueprint_generator.BlueprintGenerator._BlueprintGenerator__loadVehicleCompound (Runtime class dictionary)
- helpers.blueprint_generator.BlueprintGenerator — DECLARES_METHOD → helpers.blueprint_generator.BlueprintGenerator._BlueprintGenerator__onResourcesLoaded (Runtime class dictionary)
- helpers.blueprint_generator.BlueprintGenerator — DECLARES_METHOD → helpers.blueprint_generator.BlueprintGenerator._BlueprintGenerator__readConfig (Runtime class dictionary)
- helpers.blueprint_generator.BlueprintGenerator — DECLARES_METHOD → helpers.blueprint_generator.BlueprintGenerator.cancel (Runtime class dictionary)
- helpers.blueprint_generator.BlueprintGenerator — DECLARES_METHOD → helpers.blueprint_generator.BlueprintGenerator.fini (Runtime class dictionary)
- helpers.blueprint_generator.BlueprintGenerator — DECLARES_METHOD → helpers.blueprint_generator.BlueprintGenerator.generate (Runtime class dictionary)
- helpers.blueprint_generator.BlueprintGenerator — DECLARES_METHOD → helpers.blueprint_generator.BlueprintGenerator.init (Runtime class dictionary)
- helpers.blueprint_generator.BlueprintGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.blueprint_generator.ModelsSetParams — DECLARES_METHOD → helpers.blueprint_generator.ModelsSetParams._asdict (Runtime class dictionary)
- helpers.blueprint_generator.ModelsSetParams — DECLARES_METHOD → helpers.blueprint_generator.ModelsSetParams._make (Runtime class dictionary)
- helpers.blueprint_generator.ModelsSetParams — DECLARES_METHOD → helpers.blueprint_generator.ModelsSetParams._replace (Runtime class dictionary)
- helpers.blueprint_generator.ModelsSetParams — DECLARES_PROPERTY → helpers.blueprint_generator.ModelsSetParams.attachments (Runtime property descriptor)
- helpers.blueprint_generator.ModelsSetParams — DECLARES_PROPERTY → helpers.blueprint_generator.ModelsSetParams.skin (Runtime property descriptor)
- helpers.blueprint_generator.ModelsSetParams — DECLARES_PROPERTY → helpers.blueprint_generator.ModelsSetParams.state (Runtime property descriptor)
- helpers.blueprint_generator.ModelsSetParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- helpers.blueprint_generator._BpLayout — DECLARES_METHOD → helpers.blueprint_generator._BpLayout._asdict (Runtime class dictionary)
- helpers.blueprint_generator._BpLayout — DECLARES_METHOD → helpers.blueprint_generator._BpLayout._make (Runtime class dictionary)
- helpers.blueprint_generator._BpLayout — DECLARES_METHOD → helpers.blueprint_generator._BpLayout._replace (Runtime class dictionary)
- helpers.blueprint_generator._BpLayout — DECLARES_PROPERTY → helpers.blueprint_generator._BpLayout.lodIdx (Runtime property descriptor)
- helpers.blueprint_generator._BpLayout — DECLARES_PROPERTY → helpers.blueprint_generator._BpLayout.projections (Runtime property descriptor)
- helpers.blueprint_generator._BpLayout — INHERITS → __builtin__.tuple (Runtime class __bases__)
- helpers.blueprint_generator._BpProjections — DECLARES_METHOD → helpers.blueprint_generator._BpProjections._asdict (Runtime class dictionary)
- helpers.blueprint_generator._BpProjections — DECLARES_METHOD → helpers.blueprint_generator._BpProjections._make (Runtime class dictionary)
- helpers.blueprint_generator._BpProjections — DECLARES_METHOD → helpers.blueprint_generator._BpProjections._replace (Runtime class dictionary)
- helpers.blueprint_generator._BpProjections — DECLARES_PROPERTY → helpers.blueprint_generator._BpProjections.front (Runtime property descriptor)
- helpers.blueprint_generator._BpProjections — DECLARES_PROPERTY → helpers.blueprint_generator._BpProjections.isometric (Runtime property descriptor)
- helpers.blueprint_generator._BpProjections — DECLARES_PROPERTY → helpers.blueprint_generator._BpProjections.left (Runtime property descriptor)
- helpers.blueprint_generator._BpProjections — DECLARES_PROPERTY → helpers.blueprint_generator._BpProjections.top (Runtime property descriptor)
- helpers.blueprint_generator._BpProjections — INHERITS → __builtin__.tuple (Runtime class __bases__)
- helpers.blueprint_generator — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- helpers.blueprint_generator — EXPOSES_RUNTIME_INSTANCE → helpers.blueprint_generator.BlueprintGenerator (Instance found in module global namespace)
- helpers.blueprint_generator — EXPOSES_RUNTIME_INSTANCE → helpers.blueprint_generator.BpLayout (Instance found in module global namespace)
- helpers.blueprint_generator — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- helpers.blueprint_generator — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.blueprint_generator — IMPORTS → Math (Runtime module namespace reference)
- helpers.blueprint_generator — IMPORTS → ResMgr (Runtime module namespace reference)
- helpers.blueprint_generator — IMPORTS → items.vehicles (Runtime module namespace reference)
- helpers.blueprint_generator — IMPORTS → logging (Runtime module namespace reference)
- helpers.blueprint_generator — IMPORTS → typing (Runtime module namespace reference)
- helpers.blueprint_generator — IMPORTS → vehicle_systems.model_assembler (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:12Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 42 relationships.
