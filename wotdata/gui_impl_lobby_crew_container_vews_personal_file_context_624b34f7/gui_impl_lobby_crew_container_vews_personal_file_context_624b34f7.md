# gui.impl.lobby.crew.container_vews.personal_file.context runtime API

- Module: gui.impl.lobby.crew.container_vews.personal_file.context
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:38Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.container_vews.personal_file.context

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BasePersonalCaseContext", 
    "PersonalFileViewContext", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "getTmanNewSkillCount", 
    "typing"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getRetrainPrice", 
    "_getUniqueVoiceoverParams", 
    "_retrainPrice", 
    "_specialSounds", 
    "_voiceoverParams", 
    "retrainPrice", 
    "tankmanCurrentVehicle", 
    "tankmanNativeVehicle", 
    "update", 
    "voiceoverParams"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.context.TankmanContext"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext._getRetrainPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/common/base_personal_case_context.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext._getUniqueVoiceoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/common/base_personal_case_context.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext.retrainPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext.tankmanCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext.tankmanNativeVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext.update

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/common/base_personal_case_context.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext.voiceoverParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_availableSkillsCount", 
    "_calcSkillsCountAndLevel", 
    "_lastSkillLevel", 
    "_skillAnimationsSkipped", 
    "availableSkillsCount", 
    "getInstalledBooster", 
    "hasDropSkillDiscount", 
    "hasIncreaseDiscount", 
    "lastSkillLevel", 
    "resetDisabled", 
    "skillAnimationsSkipped", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext._calcSkillsCountAndLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/context.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.availableSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext"
}

### gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.getInstalledBooster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/context.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.hasDropSkillDiscount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext"
}

### gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.hasIncreaseDiscount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext"
}

### gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.lastSkillLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext"
}

### gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.resetDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext"
}

### gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.skillAnimationsSkipped

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext"
}

### gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tankmanID", 
      "skillAnimationsSkipped"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/personal_file/context.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.personal_file.context.SKILL_EFFICIENCY_UNTRAINED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.container_vews.personal_file.context.getTmanNewSkillCount

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "tankman", 
      "useOnlyFull", 
      "withFree"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_helpers.py", 
    "first_line": 42, 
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

- gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext._getRetrainPrice (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext._getUniqueVoiceoverParams (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext.retrainPrice (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext.tankmanCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext.tankmanNativeVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext.voiceoverParams (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext — INHERITS → gui.impl.lobby.container_views.base.context.TankmanContext (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext._calcSkillsCountAndLevel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.getInstalledBooster (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.availableSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.hasDropSkillDiscount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.hasIncreaseDiscount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.lastSkillLevel (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.resetDisabled (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.skillAnimationsSkipped (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext — INHERITS → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.context — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:38Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 19 relationships.
