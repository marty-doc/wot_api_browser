# SpaceVisibilityFlags runtime API

- Module: SpaceVisibilityFlags
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:13Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### SpaceVisibilityFlags

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ARENA_GAMEPLAY_IDS", 
    "HANGAR_VISIBILITY_TAGS", 
    "LOG_WARNING", 
    "ResMgr", 
    "SoftException", 
    "SpaceVisibilityFlags", 
    "SpaceVisibilityFlagsFactory", 
    "_openSection", 
    "absolute_import", 
    "viewvalues"
  ]
}

### SpaceVisibilityFlags.HANGAR_VISIBILITY_TAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL_BITS_DEFAULT", 
    "FIRST_BIT_RANKED", 
    "FIRST_BIT_REGIONS", 
    "IDS", 
    "LAYERS", 
    "NAMES", 
    "RANKED_TAGS", 
    "REGIONS"
  ], 
  "bases": []
}

### SpaceVisibilityFlags.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### SpaceVisibilityFlags.ResMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addToCache", 
    "findFirstPathOccurrence", 
    "isInCache", 
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SpaceVisibilityFlags.ResMgr.addToCache

- Kind: method
- Signature: (ftPath, xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.ResMgr"
}

### SpaceVisibilityFlags.ResMgr.findFirstPathOccurrence

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.ResMgr"
}

### SpaceVisibilityFlags.ResMgr.isInCache

- Kind: method
- Signature: (filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.ResMgr"
}

### SpaceVisibilityFlags.ResMgr.openSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.ResMgr"
}

### SpaceVisibilityFlags.ResMgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.ResMgr"
}

### SpaceVisibilityFlags.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### SpaceVisibilityFlags.SpaceVisibilityFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "FLAGS_CONFIG_SECTION", 
    "_CONFIG_DIRECTORY", 
    "_CONFIG_FILE", 
    "_ERROR_BIT_INDEX", 
    "_HANGAR_CONFIG_SECTION", 
    "_SERVER_FLAGS_NUMBER", 
    "_SpaceVisibilityFlags__formMapping", 
    "_SpaceVisibilityFlags__formSettingPath", 
    "_SpaceVisibilityFlags__isHangarSpace", 
    "getMaskForGameplayID", 
    "getMaskForGameplayIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SpaceVisibilityFlags.SpaceVisibilityFlags._SpaceVisibilityFlags__formMapping

- Kind: method
- Signature: (self, flagsSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.SpaceVisibilityFlags"
}

### SpaceVisibilityFlags.SpaceVisibilityFlags._SpaceVisibilityFlags__formSettingPath

- Kind: method
- Signature: (geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.SpaceVisibilityFlags"
}

### SpaceVisibilityFlags.SpaceVisibilityFlags._SpaceVisibilityFlags__isHangarSpace

- Kind: method
- Signature: (settingsSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.SpaceVisibilityFlags"
}

### SpaceVisibilityFlags.SpaceVisibilityFlags.getMaskForGameplayID

- Kind: method
- Signature: (self, gameplayID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.SpaceVisibilityFlags"
}

### SpaceVisibilityFlags.SpaceVisibilityFlags.getMaskForGameplayIDs

- Kind: method
- Signature: (self, gameplayIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.SpaceVisibilityFlags"
}

### SpaceVisibilityFlags.SpaceVisibilityFlagsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_g_cache", 
    "create"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SpaceVisibilityFlags.SpaceVisibilityFlagsFactory.create

- Kind: method
- Signature: (geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpaceVisibilityFlags.SpaceVisibilityFlagsFactory"
}

### SpaceVisibilityFlags._openSection

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### SpaceVisibilityFlags.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- SpaceVisibilityFlags.ResMgr — DECLARES_METHOD → SpaceVisibilityFlags.ResMgr.addToCache (Runtime class dictionary)
- SpaceVisibilityFlags.ResMgr — DECLARES_METHOD → SpaceVisibilityFlags.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- SpaceVisibilityFlags.ResMgr — DECLARES_METHOD → SpaceVisibilityFlags.ResMgr.isInCache (Runtime class dictionary)
- SpaceVisibilityFlags.ResMgr — DECLARES_METHOD → SpaceVisibilityFlags.ResMgr.openSection (Runtime class dictionary)
- SpaceVisibilityFlags.ResMgr — DECLARES_METHOD → SpaceVisibilityFlags.ResMgr.purge (Runtime class dictionary)
- SpaceVisibilityFlags.ResMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- SpaceVisibilityFlags.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- SpaceVisibilityFlags.SpaceVisibilityFlagsFactory — DECLARES_METHOD → SpaceVisibilityFlags.SpaceVisibilityFlagsFactory.create (Runtime class dictionary)
- SpaceVisibilityFlags.SpaceVisibilityFlagsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- SpaceVisibilityFlags.SpaceVisibilityFlags — DECLARES_METHOD → SpaceVisibilityFlags.SpaceVisibilityFlags._SpaceVisibilityFlags__formMapping (Runtime class dictionary)
- SpaceVisibilityFlags.SpaceVisibilityFlags — DECLARES_METHOD → SpaceVisibilityFlags.SpaceVisibilityFlags._SpaceVisibilityFlags__formSettingPath (Runtime class dictionary)
- SpaceVisibilityFlags.SpaceVisibilityFlags — DECLARES_METHOD → SpaceVisibilityFlags.SpaceVisibilityFlags._SpaceVisibilityFlags__isHangarSpace (Runtime class dictionary)
- SpaceVisibilityFlags.SpaceVisibilityFlags — DECLARES_METHOD → SpaceVisibilityFlags.SpaceVisibilityFlags.getMaskForGameplayID (Runtime class dictionary)
- SpaceVisibilityFlags.SpaceVisibilityFlags — DECLARES_METHOD → SpaceVisibilityFlags.SpaceVisibilityFlags.getMaskForGameplayIDs (Runtime class dictionary)
- SpaceVisibilityFlags.SpaceVisibilityFlags — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:13Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 15 relationships.
