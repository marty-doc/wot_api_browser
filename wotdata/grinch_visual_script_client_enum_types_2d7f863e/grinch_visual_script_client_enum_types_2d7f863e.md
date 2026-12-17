# grinch.visual_script_client.enum_types runtime API

- Module: grinch.visual_script_client.enum_types
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:52Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### grinch.visual_script_client.enum_types

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ASPECT", 
    "Any", 
    "MissileLauncherStateEnum", 
    "MissileLauncherStatuses", 
    "VScriptEnum", 
    "absolute_import"
  ]
}

### grinch.visual_script_client.enum_types.ASPECT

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

### grinch.visual_script_client.enum_types.MissileLauncherStateEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### grinch.visual_script_client.enum_types.MissileLauncherStateEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.enum_types.MissileLauncherStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/enum_types.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.enum_types.MissileLauncherStateEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.enum_types.MissileLauncherStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/enum_types.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.enum_types.MissileLauncherStateEnum.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.enum_types.MissileLauncherStateEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/enum_types.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.enum_types.MissileLauncherStatuses

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CANCEL_PREPARING", 
    "IDLE", 
    "PREPARING", 
    "RELOADING", 
    "SHOT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch.visual_script_client.enum_types.VScriptEnum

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

### grinch.visual_script_client.enum_types.VScriptEnum._vs_collectEnumEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.enum_types.VScriptEnum", 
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

### grinch.visual_script_client.enum_types.VScriptEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.enum_types.VScriptEnum", 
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

### grinch.visual_script_client.enum_types.VScriptEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.enum_types.VScriptEnum", 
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

### grinch.visual_script_client.enum_types.VScriptEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.enum_types.VScriptEnum", 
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

### grinch.visual_script_client.enum_types.VScriptEnum.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.enum_types.VScriptEnum", 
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

- grinch.visual_script_client.enum_types.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.enum_types.MissileLauncherStateEnum — DECLARES_METHOD → grinch.visual_script_client.enum_types.MissileLauncherStateEnum.vs_aspects (Runtime class dictionary)
- grinch.visual_script_client.enum_types.MissileLauncherStateEnum — DECLARES_METHOD → grinch.visual_script_client.enum_types.MissileLauncherStateEnum.vs_enum (Runtime class dictionary)
- grinch.visual_script_client.enum_types.MissileLauncherStateEnum — DECLARES_METHOD → grinch.visual_script_client.enum_types.MissileLauncherStateEnum.vs_name (Runtime class dictionary)
- grinch.visual_script_client.enum_types.MissileLauncherStateEnum — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- grinch.visual_script_client.enum_types.MissileLauncherStatuses — INHERITS → enum.IntEnum (Runtime class __bases__)
- grinch.visual_script_client.enum_types.VScriptEnum — DECLARES_METHOD → grinch.visual_script_client.enum_types.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- grinch.visual_script_client.enum_types.VScriptEnum — DECLARES_METHOD → grinch.visual_script_client.enum_types.VScriptEnum.slotType (Runtime class dictionary)
- grinch.visual_script_client.enum_types.VScriptEnum — DECLARES_METHOD → grinch.visual_script_client.enum_types.VScriptEnum.vs_aspects (Runtime class dictionary)
- grinch.visual_script_client.enum_types.VScriptEnum — DECLARES_METHOD → grinch.visual_script_client.enum_types.VScriptEnum.vs_enum (Runtime class dictionary)
- grinch.visual_script_client.enum_types.VScriptEnum — DECLARES_METHOD → grinch.visual_script_client.enum_types.VScriptEnum.vs_name (Runtime class dictionary)
- grinch.visual_script_client.enum_types.VScriptEnum — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:52Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 12 relationships.
