# ExtensionsManager runtime API

- Module: ExtensionsManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:14Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### ExtensionsManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BigWorld", 
    "Extension", 
    "ExtensionsManager", 
    "ResMgr", 
    "_EXTENSIONS_ABS_DIR", 
    "_EXTENSIONS_RELATIVE_DIR", 
    "_EXTENSION_IMPORT_PATHS", 
    "_EXTENSION_PATH_TEMPLATE", 
    "_EXT_FORMATTER", 
    "_EXT_FORMATTER_ARGUMENT", 
    "_SETTINGS_FORMATTER", 
    "absolute_import", 
    "g_extensionsManager", 
    "makeExtensionPath", 
    "namedtuple"
  ]
}

### ExtensionsManager.Extension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Extension(path, name, isEnabled, dirName, personality, commonPersonality, editorPersonality)

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "commonPersonality", 
    "dirName", 
    "editorPersonality", 
    "isEnabled", 
    "name", 
    "path", 
    "personality"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### ExtensionsManager.Extension._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtensionsManager.Extension"
}

### ExtensionsManager.Extension._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Extension object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "ExtensionsManager.Extension"
}

### ExtensionsManager.Extension._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Extension object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "ExtensionsManager.Extension"
}

### ExtensionsManager.Extension.commonPersonality

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtensionsManager.Extension"
}

### ExtensionsManager.Extension.dirName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtensionsManager.Extension"
}

### ExtensionsManager.Extension.editorPersonality

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtensionsManager.Extension"
}

### ExtensionsManager.Extension.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtensionsManager.Extension"
}

### ExtensionsManager.Extension.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtensionsManager.Extension"
}

### ExtensionsManager.Extension.path

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtensionsManager.Extension"
}

### ExtensionsManager.Extension.personality

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtensionsManager.Extension"
}

### ExtensionsManager.ExtensionsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_extensions", 
    "_getExtensionsDirList", 
    "_readExtension", 
    "_readExtensions", 
    "activeExtensions", 
    "activePaths", 
    "extensions", 
    "getExtensionPath", 
    "hasExtensions"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ExtensionsManager.ExtensionsManager._getExtensionsDirList

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtensionsManager.ExtensionsManager"
}

### ExtensionsManager.ExtensionsManager._readExtension

- Kind: method
- Signature: (root)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtensionsManager.ExtensionsManager"
}

### ExtensionsManager.ExtensionsManager._readExtensions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtensionsManager.ExtensionsManager"
}

### ExtensionsManager.ExtensionsManager.activeExtensions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtensionsManager.ExtensionsManager"
}

### ExtensionsManager.ExtensionsManager.activePaths

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtensionsManager.ExtensionsManager"
}

### ExtensionsManager.ExtensionsManager.extensions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ExtensionsManager.ExtensionsManager"
}

### ExtensionsManager.ExtensionsManager.getExtensionPath

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtensionsManager.ExtensionsManager"
}

### ExtensionsManager.ExtensionsManager.hasExtensions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ExtensionsManager.ExtensionsManager"
}

### ExtensionsManager._EXTENSIONS_ABS_DIR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ExtensionsManager._EXTENSIONS_RELATIVE_DIR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ExtensionsManager._EXTENSION_PATH_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ExtensionsManager._EXT_FORMATTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ExtensionsManager._EXT_FORMATTER_ARGUMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ExtensionsManager._SETTINGS_FORMATTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ExtensionsManager.makeExtensionPath

- Kind: function
- Signature: (extension, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ExtensionsManager.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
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

- ExtensionsManager.ExtensionsManager — DECLARES_METHOD → ExtensionsManager.ExtensionsManager._getExtensionsDirList (Runtime class dictionary)
- ExtensionsManager.ExtensionsManager — DECLARES_METHOD → ExtensionsManager.ExtensionsManager._readExtension (Runtime class dictionary)
- ExtensionsManager.ExtensionsManager — DECLARES_METHOD → ExtensionsManager.ExtensionsManager._readExtensions (Runtime class dictionary)
- ExtensionsManager.ExtensionsManager — DECLARES_METHOD → ExtensionsManager.ExtensionsManager.getExtensionPath (Runtime class dictionary)
- ExtensionsManager.ExtensionsManager — DECLARES_METHOD → ExtensionsManager.ExtensionsManager.hasExtensions (Runtime class dictionary)
- ExtensionsManager.ExtensionsManager — DECLARES_PROPERTY → ExtensionsManager.ExtensionsManager.activeExtensions (Runtime property descriptor)
- ExtensionsManager.ExtensionsManager — DECLARES_PROPERTY → ExtensionsManager.ExtensionsManager.activePaths (Runtime property descriptor)
- ExtensionsManager.ExtensionsManager — DECLARES_PROPERTY → ExtensionsManager.ExtensionsManager.extensions (Runtime property descriptor)
- ExtensionsManager.ExtensionsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- ExtensionsManager.Extension — DECLARES_METHOD → ExtensionsManager.Extension._asdict (Runtime class dictionary)
- ExtensionsManager.Extension — DECLARES_METHOD → ExtensionsManager.Extension._make (Runtime class dictionary)
- ExtensionsManager.Extension — DECLARES_METHOD → ExtensionsManager.Extension._replace (Runtime class dictionary)
- ExtensionsManager.Extension — DECLARES_PROPERTY → ExtensionsManager.Extension.commonPersonality (Runtime property descriptor)
- ExtensionsManager.Extension — DECLARES_PROPERTY → ExtensionsManager.Extension.dirName (Runtime property descriptor)
- ExtensionsManager.Extension — DECLARES_PROPERTY → ExtensionsManager.Extension.editorPersonality (Runtime property descriptor)
- ExtensionsManager.Extension — DECLARES_PROPERTY → ExtensionsManager.Extension.isEnabled (Runtime property descriptor)
- ExtensionsManager.Extension — DECLARES_PROPERTY → ExtensionsManager.Extension.name (Runtime property descriptor)
- ExtensionsManager.Extension — DECLARES_PROPERTY → ExtensionsManager.Extension.path (Runtime property descriptor)
- ExtensionsManager.Extension — DECLARES_PROPERTY → ExtensionsManager.Extension.personality (Runtime property descriptor)
- ExtensionsManager.Extension — INHERITS → __builtin__.tuple (Runtime class __bases__)
- ExtensionsManager — IMPORTS → BigWorld (Runtime module namespace reference)
- ExtensionsManager — IMPORTS → ResMgr (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:27Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 22 relationships.
