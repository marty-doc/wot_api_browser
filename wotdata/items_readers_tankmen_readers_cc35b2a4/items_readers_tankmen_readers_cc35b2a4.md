# items.readers.tankmen_readers runtime API

- Module: items.readers.tankmen_readers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:49Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### items.readers.tankmen_readers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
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
  "callable": true
}

### items.readers.tankmen_readers._parseName

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.tankmen_readers._readGroupRoles

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.tankmen_readers._readGroupTags

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.tankmen_readers._readIDs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.tankmen_readers._readNationConfigSection

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.tankmen_readers._readRanks

- Kind: function
- Signature: (xmlCtx, subsections)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.tankmen_readers._readRoleRanks

- Kind: function
- Signature: (xmlCtx, section, ranks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.tankmen_readers._readTankmenGroup

- Kind: function
- Signature: (xmlCtx, groupName, subsection, firstNames, lastNames, icons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "callable": true
}

### items.readers.tankmen_readers.readLoreConfig

- Kind: function
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.tankmen_readers.readNationConfig

- Kind: function
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:32:49Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 6 relationships.
