# gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:13:31Z
- Symbols: 61
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "EmptySkillTooltipViewModel", 
    "SkillProgressionModel", 
    "ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getIsZeroSkill", 
    "getSkillProgressionType", 
    "setIsZeroSkill", 
    "skillProgression"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/empty_skill_tooltip_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel.getIsZeroSkill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/empty_skill_tooltip_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel.getSkillProgressionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/empty_skill_tooltip_view_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel.setIsZeroSkill

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/empty_skill_tooltip_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel.skillProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel"
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getCurrentXpValue", 
    "getDiscountValue", 
    "getIsLocked", 
    "getIsMaxSkillLevel", 
    "getSkillProgress", 
    "getTotalXpValue", 
    "getZeroSkillsCount", 
    "setCurrentXpValue", 
    "setDiscountValue", 
    "setIsLocked", 
    "setIsMaxSkillLevel", 
    "setSkillProgress", 
    "setTotalXpValue", 
    "setZeroSkillsCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.getCurrentXpValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.getDiscountValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.getIsLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.getIsMaxSkillLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.getSkillProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.getTotalXpValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.getZeroSkillsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.setCurrentXpValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.setDiscountValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.setIsLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.setIsMaxSkillLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.setSkillProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.setTotalXpValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.setZeroSkillsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel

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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

### gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel", 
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

- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel.getIsZeroSkill (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel.getSkillProgressionType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel.setIsZeroSkill (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel.skillProgression (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.EmptySkillTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.getCurrentXpValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.getDiscountValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.getIsLocked (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.getIsMaxSkillLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.getSkillProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.getTotalXpValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.getZeroSkillsCount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.setCurrentXpValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.setDiscountValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.setIsLocked (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.setIsMaxSkillLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.setSkillProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.setTotalXpValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel.setZeroSkillsCount (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.SkillProgressionModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._getArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._getBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._getMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._getReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._getResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._getString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._getValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._getView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._setArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._setBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._setMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._setReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._setResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._setString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._setValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._setView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel.commit (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel.hold (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel.rollback (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel.transaction (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.tooltips.empty_skill_tooltip_view_model.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:13:31Z | runtime_introspection | Read-only REPL inventory: 61 symbols and 60 relationships.
