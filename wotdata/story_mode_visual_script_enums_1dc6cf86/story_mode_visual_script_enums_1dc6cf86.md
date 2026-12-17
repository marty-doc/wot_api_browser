# story_mode.visual_script.enums runtime API

- Module: story_mode.visual_script.enums
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:26Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### story_mode.visual_script.enums

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ASPECT", 
    "AwarenessState", 
    "SMAwarenessStateEnum", 
    "VScriptEnum", 
    "absolute_import", 
    "typing"
  ]
}

### story_mode.visual_script.enums.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.visual_script.enums.AwarenessState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "NOT_SPOTTED", 
    "SPOTTED", 
    "SPOTTING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### story_mode.visual_script.enums.SMAwarenessStateEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "slotType", 
    "vs_aspects", 
    "vs_enum"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### story_mode.visual_script.enums.SMAwarenessStateEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.enums.SMAwarenessStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/visual_script/enums.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.enums.SMAwarenessStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.enums.SMAwarenessStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/visual_script/enums.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.enums.SMAwarenessStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.enums.SMAwarenessStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/visual_script/enums.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.enums.VScriptEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "slotType", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.visual_script.enums.VScriptEnum._vs_collectEnumEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.enums.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.enums.VScriptEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.enums.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.enums.VScriptEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.enums.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.enums.VScriptEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.enums.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.enums.VScriptEnum.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.enums.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 152, 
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

- story_mode.visual_script.enums.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.visual_script.enums.AwarenessState — INHERITS → enum.IntEnum (Runtime class __bases__)
- story_mode.visual_script.enums.SMAwarenessStateEnum — DECLARES_METHOD → story_mode.visual_script.enums.SMAwarenessStateEnum.slotType (Runtime class dictionary)
- story_mode.visual_script.enums.SMAwarenessStateEnum — DECLARES_METHOD → story_mode.visual_script.enums.SMAwarenessStateEnum.vs_aspects (Runtime class dictionary)
- story_mode.visual_script.enums.SMAwarenessStateEnum — DECLARES_METHOD → story_mode.visual_script.enums.SMAwarenessStateEnum.vs_enum (Runtime class dictionary)
- story_mode.visual_script.enums.SMAwarenessStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- story_mode.visual_script.enums.VScriptEnum — DECLARES_METHOD → story_mode.visual_script.enums.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- story_mode.visual_script.enums.VScriptEnum — DECLARES_METHOD → story_mode.visual_script.enums.VScriptEnum.slotType (Runtime class dictionary)
- story_mode.visual_script.enums.VScriptEnum — DECLARES_METHOD → story_mode.visual_script.enums.VScriptEnum.vs_aspects (Runtime class dictionary)
- story_mode.visual_script.enums.VScriptEnum — DECLARES_METHOD → story_mode.visual_script.enums.VScriptEnum.vs_enum (Runtime class dictionary)
- story_mode.visual_script.enums.VScriptEnum — DECLARES_METHOD → story_mode.visual_script.enums.VScriptEnum.vs_name (Runtime class dictionary)
- story_mode.visual_script.enums.VScriptEnum — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.visual_script.enums — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:26Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 13 relationships.
