# gui.Scaleform.framework.managers.CacheManager runtime API

- Module: gui.Scaleform.framework.managers.CacheManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:27Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.managers.CacheManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CacheManager", 
    "CacheManagerMeta", 
    "GUI_SETTINGS", 
    "absolute_import"
  ]
}

### gui.Scaleform.framework.managers.CacheManager.CacheManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getSettings"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.CacheManagerMeta.CacheManagerMeta"
  ]
}

### gui.Scaleform.framework.managers.CacheManager.CacheManager.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.CacheManager.CacheManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/CacheManager.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.CacheManager.CacheManagerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getSettings"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.framework.managers.CacheManager.CacheManagerMeta.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.CacheManager.CacheManagerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/CacheManagerMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.CacheManager.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.framework.managers.CacheManager.CacheManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.CacheManager.CacheManagerMeta.getSettings (Runtime class dictionary)
- gui.Scaleform.framework.managers.CacheManager.CacheManagerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.framework.managers.CacheManager.CacheManager — DECLARES_METHOD → gui.Scaleform.framework.managers.CacheManager.CacheManager.getSettings (Runtime class dictionary)
- gui.Scaleform.framework.managers.CacheManager.CacheManager — INHERITS → gui.Scaleform.framework.entities.abstract.CacheManagerMeta.CacheManagerMeta (Runtime class __bases__)
- gui.Scaleform.framework.managers.CacheManager — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:27Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
