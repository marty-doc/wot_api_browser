# items.readers.tankmen_readers runtime API

- Module: items.readers.tankmen_readers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:34Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### items.readers.tankmen_readers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "IS_BOT", 
    "IS_CLIENT", 
    "IS_WEB", 
    "ResMgr", 
    "_parseIcon", 
    "_parseName", 
    "_readGroupRoles", 
    "_readGroupTags", 
    "_readIDs", 
    "_readNationConfigSection", 
    "_readRanks", 
    "_readRoleRanks", 
    "_readTankmenGroup", 
    "_xml", 
    "absolute_import", 
    "component_constants", 
    "intern", 
    "readLoreConfig", 
    "readNationConfig", 
    "shared_components", 
    "skills_constants", 
    "tankmen_components"
  ]
}

### items.readers.tankmen_readers.IS_BOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.readers.tankmen_readers.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.readers.tankmen_readers.IS_WEB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.readers.tankmen_readers._parseIcon

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/tankmen_readers.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.tankmen_readers._parseName

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/tankmen_readers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.tankmen_readers._readGroupRoles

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
    "filename": "scripts/common/items/readers/tankmen_readers.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.tankmen_readers._readGroupTags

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
    "filename": "scripts/common/items/readers/tankmen_readers.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.tankmen_readers._readIDs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "subsections", 
      "accumulator", 
      "parser"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/readers/tankmen_readers.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.tankmen_readers._readNationConfigSection

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/tankmen_readers.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.tankmen_readers._readRanks

- Kind: function
- Signature: (xmlCtx, subsections)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "subsections"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/tankmen_readers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.tankmen_readers._readRoleRanks

- Kind: function
- Signature: (xmlCtx, section, ranks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "ranks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/tankmen_readers.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.tankmen_readers._readTankmenGroup

- Kind: function
- Signature: (xmlCtx, groupName, subsection, firstNames, lastNames, icons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "xmlCtx", 
      "groupName", 
      "subsection", 
      "firstNames", 
      "lastNames", 
      "icons"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/tankmen_readers.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.tankmen_readers.intern

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "intern(string) -> string\n\n``Intern'' the given string.  This enters the string in the (global)\ntable of interned strings whose purpose is to speed up dictionary lookups.\nReturn the string itself or the previously interned string object with the\nsame value.", 
    "kind": "native_callable"
  }
}

### items.readers.tankmen_readers.readLoreConfig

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
    "filename": "scripts/common/items/readers/tankmen_readers.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.tankmen_readers.readNationConfig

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
    "filename": "scripts/common/items/readers/tankmen_readers.py", 
    "first_line": 292, 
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

- items.readers.tankmen_readers — IMPORTS → ResMgr (Runtime module namespace reference)
- items.readers.tankmen_readers — IMPORTS → items._xml (Runtime module namespace reference)
- items.readers.tankmen_readers — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- items.readers.tankmen_readers — IMPORTS → items.components.shared_components (Runtime module namespace reference)
- items.readers.tankmen_readers — IMPORTS → items.components.skills_constants (Runtime module namespace reference)
- items.readers.tankmen_readers — IMPORTS → items.components.tankmen_components (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:34Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 6 relationships.
