# gui.battle_results.components.base runtime API

- Module: gui.battle_results.components.base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:03Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### gui.battle_results.components.base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "DictMeta", 
    "DirectStatsItem", 
    "LOG_WARNING", 
    "ListMeta", 
    "PropertyMeta", 
    "PropertyValue", 
    "ReprInjector", 
    "SoftException", 
    "StatsBlock", 
    "StatsComponent", 
    "StatsComponentError", 
    "StatsItem", 
    "VOMeta", 
    "_getPropertyGetter", 
    "_getPropertySetter", 
    "defaultdict", 
    "inspect", 
    "namedtuple", 
    "operator", 
    "typing"
  ]
}

### gui.battle_results.components.base.DictMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_auto", 
    "_unregistered", 
    "addMeta", 
    "clone", 
    "generateComponents", 
    "generateVO", 
    "getDefault", 
    "isComponentGenerated", 
    "registerComponent"
  ], 
  "bases": [
    "gui.battle_results.components.base.VOMeta"
  ]
}

### gui.battle_results.components.base.DictMeta.addMeta

- Kind: method
- Signature: (self, meta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.DictMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "meta"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.DictMeta.clone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.DictMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.DictMeta.generateComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.DictMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.DictMeta.generateVO

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.DictMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "components"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.DictMeta.getDefault

- Kind: method
- Signature: (self, field)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.DictMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "field"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.DictMeta.isComponentGenerated

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.DictMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.DictMeta.registerComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.DictMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.DirectStatsItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "clone", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.base.DirectStatsItem.clone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.DirectStatsItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.DirectStatsItem.setRecord

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.DirectStatsItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_results.components.base.ListMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_registered", 
    "_runtime", 
    "generateVO", 
    "getDefault", 
    "isComponentGenerated", 
    "registerComponent"
  ], 
  "bases": [
    "gui.battle_results.components.base.VOMeta"
  ]
}

### gui.battle_results.components.base.ListMeta.generateVO

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.ListMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "components"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.ListMeta.getDefault

- Kind: method
- Signature: (self, field)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.ListMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "field"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.ListMeta.isComponentGenerated

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.ListMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.ListMeta.registerComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.ListMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.PropertyMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_bind", 
    "bind", 
    "clone", 
    "generateComponents", 
    "replace"
  ], 
  "bases": [
    "gui.battle_results.components.base.DictMeta"
  ]
}

### gui.battle_results.components.base.PropertyMeta.bind

- Kind: method
- Signature: (self, clazz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.PropertyMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clazz"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.PropertyMeta.clone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.PropertyMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.PropertyMeta.generateComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.PropertyMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.PropertyMeta.replace

- Kind: method
- Signature: (self, *replace)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.PropertyMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_results.components.base.PropertyValue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PropertyValue(record, reusable)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "record", 
    "reusable"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_results.components.base.PropertyValue._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.PropertyValue", 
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

### gui.battle_results.components.base.PropertyValue._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PropertyValue object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.PropertyValue", 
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

### gui.battle_results.components.base.PropertyValue._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PropertyValue object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.PropertyValue", 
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

### gui.battle_results.components.base.PropertyValue.record

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.base.PropertyValue"
}

### gui.battle_results.components.base.PropertyValue.reusable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.base.PropertyValue"
}

### gui.battle_results.components.base.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.base.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_results.components.base.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_results.components.base.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.battle_results.components.base.StatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_components", 
    "_field", 
    "_meta", 
    "_path", 
    "_records", 
    "addComponent", 
    "addNextComponent", 
    "clone", 
    "getComponent", 
    "getField", 
    "getNextComponentIndex", 
    "getRecordPath", 
    "getVO", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsComponent"
  ]
}

### gui.battle_results.components.base.StatsBlock.addComponent

- Kind: method
- Signature: (self, index, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "component"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsBlock.addNextComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsBlock.clone

- Kind: method
- Signature: (self, *exclude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsBlock.getComponent

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsBlock.getField

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsBlock.getNextComponentIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsBlock.getRecordPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsBlock.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "addComponent", 
    "clear", 
    "clone", 
    "getComponent", 
    "getField", 
    "getRecordPath", 
    "getVO", 
    "setRecord"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.base.StatsComponent.addComponent

- Kind: method
- Signature: (self, index, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "component"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsComponent.clone

- Kind: method
- Signature: (self, *exclude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsComponent.getComponent

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsComponent.getField

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsComponent.getRecordPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsComponent.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsComponent.setRecord

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsComponentError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.battle_results.components.base.StatsItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_convert", 
    "_field", 
    "_path", 
    "_value", 
    "addComponent", 
    "clone", 
    "getComponent", 
    "getField", 
    "getRecordPath", 
    "getVO", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsComponent"
  ]
}

### gui.battle_results.components.base.StatsItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsItem.addComponent

- Kind: method
- Signature: (self, index, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "component"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsItem.clone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsItem.getComponent

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsItem.getField

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsItem.getRecordPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsItem.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.StatsItem.setRecord

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.StatsItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.VOMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_meta", 
    "addMeta", 
    "bind", 
    "clone", 
    "generateComponents", 
    "generateVO", 
    "getDefault", 
    "isComponentGenerated", 
    "registerComponent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.base.VOMeta.addMeta

- Kind: method
- Signature: (self, meta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.VOMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "meta"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.VOMeta.bind

- Kind: method
- Signature: (self, clazz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.VOMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clazz"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.VOMeta.clone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.VOMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.VOMeta.generateComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.VOMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.VOMeta.generateVO

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.VOMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "components"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.VOMeta.getDefault

- Kind: method
- Signature: (self, field)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.VOMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "field"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.VOMeta.isComponentGenerated

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.VOMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.VOMeta.registerComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.base.VOMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base._getPropertyGetter

- Kind: function
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "idx"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base._getPropertySetter

- Kind: function
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "idx"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/base.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.base.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.battle_results.components.base.namedtuple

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_results.components.base.DictMeta — DECLARES_METHOD → gui.battle_results.components.base.DictMeta.addMeta (Runtime class dictionary)
- gui.battle_results.components.base.DictMeta — DECLARES_METHOD → gui.battle_results.components.base.DictMeta.clone (Runtime class dictionary)
- gui.battle_results.components.base.DictMeta — DECLARES_METHOD → gui.battle_results.components.base.DictMeta.generateComponents (Runtime class dictionary)
- gui.battle_results.components.base.DictMeta — DECLARES_METHOD → gui.battle_results.components.base.DictMeta.generateVO (Runtime class dictionary)
- gui.battle_results.components.base.DictMeta — DECLARES_METHOD → gui.battle_results.components.base.DictMeta.getDefault (Runtime class dictionary)
- gui.battle_results.components.base.DictMeta — DECLARES_METHOD → gui.battle_results.components.base.DictMeta.isComponentGenerated (Runtime class dictionary)
- gui.battle_results.components.base.DictMeta — DECLARES_METHOD → gui.battle_results.components.base.DictMeta.registerComponent (Runtime class dictionary)
- gui.battle_results.components.base.DictMeta — INHERITS → gui.battle_results.components.base.VOMeta (Runtime class __bases__)
- gui.battle_results.components.base.DirectStatsItem — DECLARES_METHOD → gui.battle_results.components.base.DirectStatsItem.clone (Runtime class dictionary)
- gui.battle_results.components.base.DirectStatsItem — DECLARES_METHOD → gui.battle_results.components.base.DirectStatsItem.setRecord (Runtime class dictionary)
- gui.battle_results.components.base.DirectStatsItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.base.ListMeta — DECLARES_METHOD → gui.battle_results.components.base.ListMeta.generateVO (Runtime class dictionary)
- gui.battle_results.components.base.ListMeta — DECLARES_METHOD → gui.battle_results.components.base.ListMeta.getDefault (Runtime class dictionary)
- gui.battle_results.components.base.ListMeta — DECLARES_METHOD → gui.battle_results.components.base.ListMeta.isComponentGenerated (Runtime class dictionary)
- gui.battle_results.components.base.ListMeta — DECLARES_METHOD → gui.battle_results.components.base.ListMeta.registerComponent (Runtime class dictionary)
- gui.battle_results.components.base.ListMeta — INHERITS → gui.battle_results.components.base.VOMeta (Runtime class __bases__)
- gui.battle_results.components.base.PropertyMeta — DECLARES_METHOD → gui.battle_results.components.base.PropertyMeta.bind (Runtime class dictionary)
- gui.battle_results.components.base.PropertyMeta — DECLARES_METHOD → gui.battle_results.components.base.PropertyMeta.clone (Runtime class dictionary)
- gui.battle_results.components.base.PropertyMeta — DECLARES_METHOD → gui.battle_results.components.base.PropertyMeta.generateComponents (Runtime class dictionary)
- gui.battle_results.components.base.PropertyMeta — DECLARES_METHOD → gui.battle_results.components.base.PropertyMeta.replace (Runtime class dictionary)
- gui.battle_results.components.base.PropertyMeta — INHERITS → gui.battle_results.components.base.DictMeta (Runtime class __bases__)
- gui.battle_results.components.base.PropertyValue — DECLARES_METHOD → gui.battle_results.components.base.PropertyValue._asdict (Runtime class dictionary)
- gui.battle_results.components.base.PropertyValue — DECLARES_METHOD → gui.battle_results.components.base.PropertyValue._make (Runtime class dictionary)
- gui.battle_results.components.base.PropertyValue — DECLARES_METHOD → gui.battle_results.components.base.PropertyValue._replace (Runtime class dictionary)
- gui.battle_results.components.base.PropertyValue — DECLARES_PROPERTY → gui.battle_results.components.base.PropertyValue.record (Runtime property descriptor)
- gui.battle_results.components.base.PropertyValue — DECLARES_PROPERTY → gui.battle_results.components.base.PropertyValue.reusable (Runtime property descriptor)
- gui.battle_results.components.base.PropertyValue — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.components.base.ReprInjector — DECLARES_METHOD → gui.battle_results.components.base.ReprInjector.simple (Runtime class dictionary)
- gui.battle_results.components.base.ReprInjector — DECLARES_METHOD → gui.battle_results.components.base.ReprInjector.withParent (Runtime class dictionary)
- gui.battle_results.components.base.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.base.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.battle_results.components.base.StatsBlock — DECLARES_METHOD → gui.battle_results.components.base.StatsBlock.addComponent (Runtime class dictionary)
- gui.battle_results.components.base.StatsBlock — DECLARES_METHOD → gui.battle_results.components.base.StatsBlock.addNextComponent (Runtime class dictionary)
- gui.battle_results.components.base.StatsBlock — DECLARES_METHOD → gui.battle_results.components.base.StatsBlock.clone (Runtime class dictionary)
- gui.battle_results.components.base.StatsBlock — DECLARES_METHOD → gui.battle_results.components.base.StatsBlock.getComponent (Runtime class dictionary)
- gui.battle_results.components.base.StatsBlock — DECLARES_METHOD → gui.battle_results.components.base.StatsBlock.getField (Runtime class dictionary)
- gui.battle_results.components.base.StatsBlock — DECLARES_METHOD → gui.battle_results.components.base.StatsBlock.getNextComponentIndex (Runtime class dictionary)
- gui.battle_results.components.base.StatsBlock — DECLARES_METHOD → gui.battle_results.components.base.StatsBlock.getRecordPath (Runtime class dictionary)
- gui.battle_results.components.base.StatsBlock — DECLARES_METHOD → gui.battle_results.components.base.StatsBlock.getVO (Runtime class dictionary)
- gui.battle_results.components.base.StatsBlock — DECLARES_METHOD → gui.battle_results.components.base.StatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.base.StatsBlock — INHERITS → gui.battle_results.components.base.StatsComponent (Runtime class __bases__)
- gui.battle_results.components.base.StatsComponentError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.battle_results.components.base.StatsComponent — DECLARES_METHOD → gui.battle_results.components.base.StatsComponent.addComponent (Runtime class dictionary)
- gui.battle_results.components.base.StatsComponent — DECLARES_METHOD → gui.battle_results.components.base.StatsComponent.clear (Runtime class dictionary)
- gui.battle_results.components.base.StatsComponent — DECLARES_METHOD → gui.battle_results.components.base.StatsComponent.clone (Runtime class dictionary)
- gui.battle_results.components.base.StatsComponent — DECLARES_METHOD → gui.battle_results.components.base.StatsComponent.getComponent (Runtime class dictionary)
- gui.battle_results.components.base.StatsComponent — DECLARES_METHOD → gui.battle_results.components.base.StatsComponent.getField (Runtime class dictionary)
- gui.battle_results.components.base.StatsComponent — DECLARES_METHOD → gui.battle_results.components.base.StatsComponent.getRecordPath (Runtime class dictionary)
- gui.battle_results.components.base.StatsComponent — DECLARES_METHOD → gui.battle_results.components.base.StatsComponent.getVO (Runtime class dictionary)
- gui.battle_results.components.base.StatsComponent — DECLARES_METHOD → gui.battle_results.components.base.StatsComponent.setRecord (Runtime class dictionary)
- gui.battle_results.components.base.StatsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.base.StatsItem — DECLARES_METHOD → gui.battle_results.components.base.StatsItem._convert (Runtime class dictionary)
- gui.battle_results.components.base.StatsItem — DECLARES_METHOD → gui.battle_results.components.base.StatsItem.addComponent (Runtime class dictionary)
- gui.battle_results.components.base.StatsItem — DECLARES_METHOD → gui.battle_results.components.base.StatsItem.clone (Runtime class dictionary)
- gui.battle_results.components.base.StatsItem — DECLARES_METHOD → gui.battle_results.components.base.StatsItem.getComponent (Runtime class dictionary)
- gui.battle_results.components.base.StatsItem — DECLARES_METHOD → gui.battle_results.components.base.StatsItem.getField (Runtime class dictionary)
- gui.battle_results.components.base.StatsItem — DECLARES_METHOD → gui.battle_results.components.base.StatsItem.getRecordPath (Runtime class dictionary)
- gui.battle_results.components.base.StatsItem — DECLARES_METHOD → gui.battle_results.components.base.StatsItem.getVO (Runtime class dictionary)
- gui.battle_results.components.base.StatsItem — DECLARES_METHOD → gui.battle_results.components.base.StatsItem.setRecord (Runtime class dictionary)
- gui.battle_results.components.base.StatsItem — INHERITS → gui.battle_results.components.base.StatsComponent (Runtime class __bases__)
- gui.battle_results.components.base.VOMeta — DECLARES_METHOD → gui.battle_results.components.base.VOMeta.addMeta (Runtime class dictionary)
- gui.battle_results.components.base.VOMeta — DECLARES_METHOD → gui.battle_results.components.base.VOMeta.bind (Runtime class dictionary)
- gui.battle_results.components.base.VOMeta — DECLARES_METHOD → gui.battle_results.components.base.VOMeta.clone (Runtime class dictionary)
- gui.battle_results.components.base.VOMeta — DECLARES_METHOD → gui.battle_results.components.base.VOMeta.generateComponents (Runtime class dictionary)
- gui.battle_results.components.base.VOMeta — DECLARES_METHOD → gui.battle_results.components.base.VOMeta.generateVO (Runtime class dictionary)
- gui.battle_results.components.base.VOMeta — DECLARES_METHOD → gui.battle_results.components.base.VOMeta.getDefault (Runtime class dictionary)
- gui.battle_results.components.base.VOMeta — DECLARES_METHOD → gui.battle_results.components.base.VOMeta.isComponentGenerated (Runtime class dictionary)
- gui.battle_results.components.base.VOMeta — DECLARES_METHOD → gui.battle_results.components.base.VOMeta.registerComponent (Runtime class dictionary)
- gui.battle_results.components.base.VOMeta — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.base.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.battle_results.components.base — IMPORTS → inspect (Runtime module namespace reference)
- gui.battle_results.components.base — IMPORTS → operator (Runtime module namespace reference)
- gui.battle_results.components.base — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:03Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 73 relationships.
