# gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings runtime API

- Module: gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:11:18Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DefaultDialogTemplateSettings", 
    "DisplayFlags", 
    "Enum", 
    "ViewModel"
  ]
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.DefaultDialogTemplateSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.DefaultDialogTemplateSettings._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.DefaultDialogTemplateSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/template_settings/default_dialog_template_settings.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.DisplayFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DISABLERESPONSIVECONTENTPOSITION", 
    "RESPONSIVECLOSEPOSITION", 
    "RESPONSIVEHEADER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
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

- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.DefaultDialogTemplateSettings — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.DefaultDialogTemplateSettings._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.DefaultDialogTemplateSettings — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.DisplayFlags — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.Enum — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.Enum._convert (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._getArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._getBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._getMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._getReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._getResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._getString (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._getValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._getView (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._setArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._setBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._setMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._setReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._setResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._setString (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._setValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._setView (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel.commit (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel.hold (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel.rollback (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel.transaction (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.template_settings.default_dialog_template_settings.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:11:18Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 43 relationships.
