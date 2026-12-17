# items.readers.skills_readers runtime API

- Module: items.readers.skills_readers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:33Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### items.readers.skills_readers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "IS_CLIENT", 
    "IS_WEB", 
    "ParamMeasureType", 
    "ParamSignType", 
    "ResMgr", 
    "SkillDescrsArg", 
    "SkillTypeName", 
    "SkillUISettings", 
    "TTCParamsArg", 
    "TTC_TOOLTIP_SECTIONS", 
    "_g_skillConfigReaders", 
    "_readBrotherhoodSkill", 
    "_readCommanderEnemyShotPredictorSkill", 
    "_readCommanderSkillWithDelaySkill", 
    "_readCommanderTutorSkill", 
    "_readCommonSkill", 
    "_readCrewMasterySkill", 
    "_readDescrArgs", 
    "_readRole", 
    "_readSkillBasics", 
    "_readTTCParams", 
    "_readUISettings", 
    "_xml", 
    "absolute_import", 
    "component_constants", 
    "namedtuple", 
    "readAutoFillConfig", 
    "readSkillsConfig", 
    "skills_components", 
    "skills_constants"
  ]
}

### items.readers.skills_readers.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.readers.skills_readers.IS_WEB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.readers.skills_readers.ParamMeasureType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "METERS", 
    "MPH", 
    "PERCENTS", 
    "PERCENT_GAP", 
    "SECONDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.readers.skills_readers.ParamSignType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MINUS", 
    "PLUS", 
    "SIGN_LESS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.readers.skills_readers.SkillDescrsArg

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SkillDescrsArg(situational, name, measureType, sign, value, isKpiVisible)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isKpiVisible", 
    "measureType", 
    "name", 
    "sign", 
    "situational", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.readers.skills_readers.SkillDescrsArg._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.skills_readers.SkillDescrsArg", 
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

### items.readers.skills_readers.SkillDescrsArg._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SkillDescrsArg object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.readers.skills_readers.SkillDescrsArg", 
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

### items.readers.skills_readers.SkillDescrsArg._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SkillDescrsArg object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.readers.skills_readers.SkillDescrsArg", 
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

### items.readers.skills_readers.SkillDescrsArg.isKpiVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillDescrsArg"
}

### items.readers.skills_readers.SkillDescrsArg.measureType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillDescrsArg"
}

### items.readers.skills_readers.SkillDescrsArg.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillDescrsArg"
}

### items.readers.skills_readers.SkillDescrsArg.sign

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillDescrsArg"
}

### items.readers.skills_readers.SkillDescrsArg.situational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillDescrsArg"
}

### items.readers.skills_readers.SkillDescrsArg.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillDescrsArg"
}

### items.readers.skills_readers.SkillTypeName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMMANDER_SPECIAL", 
    "COMMON", 
    "MAIN", 
    "SITUATIONAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.readers.skills_readers.SkillUISettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SkillUISettings(tooltipSection, typeName, kpi, params, descrArgs)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "descrArgs", 
    "kpi", 
    "params", 
    "tooltipSection", 
    "typeName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.readers.skills_readers.SkillUISettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.skills_readers.SkillUISettings", 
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

### items.readers.skills_readers.SkillUISettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SkillUISettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.readers.skills_readers.SkillUISettings", 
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

### items.readers.skills_readers.SkillUISettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SkillUISettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.readers.skills_readers.SkillUISettings", 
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

### items.readers.skills_readers.SkillUISettings.descrArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillUISettings"
}

### items.readers.skills_readers.SkillUISettings.kpi

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillUISettings"
}

### items.readers.skills_readers.SkillUISettings.params

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillUISettings"
}

### items.readers.skills_readers.SkillUISettings.tooltipSection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillUISettings"
}

### items.readers.skills_readers.SkillUISettings.typeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.SkillUISettings"
}

### items.readers.skills_readers.TTCParamsArg

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TTCParamsArg(name, situational, value)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name", 
    "situational", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.readers.skills_readers.TTCParamsArg._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.skills_readers.TTCParamsArg", 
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

### items.readers.skills_readers.TTCParamsArg._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TTCParamsArg object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.readers.skills_readers.TTCParamsArg", 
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

### items.readers.skills_readers.TTCParamsArg._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TTCParamsArg object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.readers.skills_readers.TTCParamsArg", 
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

### items.readers.skills_readers.TTCParamsArg.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.TTCParamsArg"
}

### items.readers.skills_readers.TTCParamsArg.situational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.TTCParamsArg"
}

### items.readers.skills_readers.TTCParamsArg.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.skills_readers.TTCParamsArg"
}

### items.readers.skills_readers.TTC_TOOLTIP_SECTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CREW_MASTERY", 
    "EQUIPMENT", 
    "SKILLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.readers.skills_readers._readBrotherhoodSkill

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/skills_readers.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.skills_readers._readCommanderEnemyShotPredictorSkill

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/skills_readers.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.skills_readers._readCommanderSkillWithDelaySkill

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/skills_readers.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.skills_readers._readCommanderTutorSkill

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/skills_readers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.skills_readers._readCommonSkill

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/skills_readers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.skills_readers._readCrewMasterySkill

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/skills_readers.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.skills_readers._readDescrArgs

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/skills_readers.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.skills_readers._readRole

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/skills_readers.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.skills_readers._readSkillBasics

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/skills_readers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.skills_readers._readTTCParams

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/skills_readers.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.skills_readers._readUISettings

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/skills_readers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.skills_readers.namedtuple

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

### items.readers.skills_readers.readAutoFillConfig

- Kind: function
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/skills_readers.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.skills_readers.readSkillsConfig

- Kind: function
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/skills_readers.py", 
    "first_line": 219, 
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

- items.readers.skills_readers.ParamMeasureType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.readers.skills_readers.ParamSignType — INHERITS → __builtin__.object (Runtime class __bases__)
- items.readers.skills_readers.SkillDescrsArg — DECLARES_METHOD → items.readers.skills_readers.SkillDescrsArg._asdict (Runtime class dictionary)
- items.readers.skills_readers.SkillDescrsArg — DECLARES_METHOD → items.readers.skills_readers.SkillDescrsArg._make (Runtime class dictionary)
- items.readers.skills_readers.SkillDescrsArg — DECLARES_METHOD → items.readers.skills_readers.SkillDescrsArg._replace (Runtime class dictionary)
- items.readers.skills_readers.SkillDescrsArg — DECLARES_PROPERTY → items.readers.skills_readers.SkillDescrsArg.isKpiVisible (Runtime property descriptor)
- items.readers.skills_readers.SkillDescrsArg — DECLARES_PROPERTY → items.readers.skills_readers.SkillDescrsArg.measureType (Runtime property descriptor)
- items.readers.skills_readers.SkillDescrsArg — DECLARES_PROPERTY → items.readers.skills_readers.SkillDescrsArg.name (Runtime property descriptor)
- items.readers.skills_readers.SkillDescrsArg — DECLARES_PROPERTY → items.readers.skills_readers.SkillDescrsArg.sign (Runtime property descriptor)
- items.readers.skills_readers.SkillDescrsArg — DECLARES_PROPERTY → items.readers.skills_readers.SkillDescrsArg.situational (Runtime property descriptor)
- items.readers.skills_readers.SkillDescrsArg — DECLARES_PROPERTY → items.readers.skills_readers.SkillDescrsArg.value (Runtime property descriptor)
- items.readers.skills_readers.SkillDescrsArg — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.readers.skills_readers.SkillTypeName — INHERITS → __builtin__.object (Runtime class __bases__)
- items.readers.skills_readers.SkillUISettings — DECLARES_METHOD → items.readers.skills_readers.SkillUISettings._asdict (Runtime class dictionary)
- items.readers.skills_readers.SkillUISettings — DECLARES_METHOD → items.readers.skills_readers.SkillUISettings._make (Runtime class dictionary)
- items.readers.skills_readers.SkillUISettings — DECLARES_METHOD → items.readers.skills_readers.SkillUISettings._replace (Runtime class dictionary)
- items.readers.skills_readers.SkillUISettings — DECLARES_PROPERTY → items.readers.skills_readers.SkillUISettings.descrArgs (Runtime property descriptor)
- items.readers.skills_readers.SkillUISettings — DECLARES_PROPERTY → items.readers.skills_readers.SkillUISettings.kpi (Runtime property descriptor)
- items.readers.skills_readers.SkillUISettings — DECLARES_PROPERTY → items.readers.skills_readers.SkillUISettings.params (Runtime property descriptor)
- items.readers.skills_readers.SkillUISettings — DECLARES_PROPERTY → items.readers.skills_readers.SkillUISettings.tooltipSection (Runtime property descriptor)
- items.readers.skills_readers.SkillUISettings — DECLARES_PROPERTY → items.readers.skills_readers.SkillUISettings.typeName (Runtime property descriptor)
- items.readers.skills_readers.SkillUISettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.readers.skills_readers.TTCParamsArg — DECLARES_METHOD → items.readers.skills_readers.TTCParamsArg._asdict (Runtime class dictionary)
- items.readers.skills_readers.TTCParamsArg — DECLARES_METHOD → items.readers.skills_readers.TTCParamsArg._make (Runtime class dictionary)
- items.readers.skills_readers.TTCParamsArg — DECLARES_METHOD → items.readers.skills_readers.TTCParamsArg._replace (Runtime class dictionary)
- items.readers.skills_readers.TTCParamsArg — DECLARES_PROPERTY → items.readers.skills_readers.TTCParamsArg.name (Runtime property descriptor)
- items.readers.skills_readers.TTCParamsArg — DECLARES_PROPERTY → items.readers.skills_readers.TTCParamsArg.situational (Runtime property descriptor)
- items.readers.skills_readers.TTCParamsArg — DECLARES_PROPERTY → items.readers.skills_readers.TTCParamsArg.value (Runtime property descriptor)
- items.readers.skills_readers.TTCParamsArg — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.readers.skills_readers.TTC_TOOLTIP_SECTIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- items.readers.skills_readers — IMPORTS → ResMgr (Runtime module namespace reference)
- items.readers.skills_readers — IMPORTS → items._xml (Runtime module namespace reference)
- items.readers.skills_readers — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- items.readers.skills_readers — IMPORTS → items.components.skills_components (Runtime module namespace reference)
- items.readers.skills_readers — IMPORTS → items.components.skills_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:33Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 35 relationships.
