# gui.Scaleform.framework.ScopeTemplates runtime API

- Module: gui.Scaleform.framework.ScopeTemplates
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:21Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.ScopeTemplates

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "DEFAULT_SCOPE", 
    "DYNAMIC_SCOPE", 
    "GLOBAL_SCOPE", 
    "GlobalScope", 
    "LOBBY_SUB_SCOPE", 
    "LOBBY_TOP_SUB_SCOPE", 
    "MultipleScope", 
    "SCOPE_TYPE", 
    "SimpleScope", 
    "SoftException", 
    "TOP_WINDOW_SCOPE", 
    "VIEW_SCOPE", 
    "VIEW_TYPES_TO_SCOPES", 
    "WINDOW_SCOPE", 
    "WINDOW_VIEWED_MULTISCOPE", 
    "WindowLayer", 
    "absolute_import"
  ]
}

### gui.Scaleform.framework.ScopeTemplates.DYNAMIC_SCOPE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.framework.ScopeTemplates.GlobalScope"
}

### gui.Scaleform.framework.ScopeTemplates.GLOBAL_SCOPE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.framework.ScopeTemplates.GlobalScope"
}

### gui.Scaleform.framework.ScopeTemplates.GlobalScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getRecommendedScopeData"
  ], 
  "bases": [
    "gui.Scaleform.framework.ScopeTemplates.SimpleScope"
  ]
}

### gui.Scaleform.framework.ScopeTemplates.GlobalScope.getRecommendedScopeData

- Kind: method
- Signature: (self, currentScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeTemplates.GlobalScope"
}

### gui.Scaleform.framework.ScopeTemplates.MultipleScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.ScopeTemplates.SimpleScope"
  ]
}

### gui.Scaleform.framework.ScopeTemplates.SCOPE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DEFAULT", 
    "DYNAMIC", 
    "FULLSCREEN", 
    "GLOBAL", 
    "LOBBY_SUB", 
    "LOBBY_TOP_SUB", 
    "TOP_WINDOW", 
    "VIEW", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_VIEWED_MULTISCOPE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.ScopeTemplates.SimpleScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_SimpleScope__dependencedScopes", 
    "_SimpleScope__parentScope", 
    "_SimpleScope__scopeType", 
    "_setParentScope", 
    "addDependencedScope", 
    "getRecommendedScopeData", 
    "getScopeType", 
    "isInScope", 
    "isOwnerFor", 
    "searchOwnersFor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.ScopeTemplates.SimpleScope._setParentScope

- Kind: method
- Signature: (self, parentScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeTemplates.SimpleScope"
}

### gui.Scaleform.framework.ScopeTemplates.SimpleScope.addDependencedScope

- Kind: method
- Signature: (self, simpleScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeTemplates.SimpleScope"
}

### gui.Scaleform.framework.ScopeTemplates.SimpleScope.getRecommendedScopeData

- Kind: method
- Signature: (self, currentScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeTemplates.SimpleScope"
}

### gui.Scaleform.framework.ScopeTemplates.SimpleScope.getScopeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeTemplates.SimpleScope"
}

### gui.Scaleform.framework.ScopeTemplates.SimpleScope.isInScope

- Kind: method
- Signature: (self, scopeType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeTemplates.SimpleScope"
}

### gui.Scaleform.framework.ScopeTemplates.SimpleScope.isOwnerFor

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeTemplates.SimpleScope"
}

### gui.Scaleform.framework.ScopeTemplates.SimpleScope.searchOwnersFor

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.ScopeTemplates.SimpleScope"
}

### gui.Scaleform.framework.ScopeTemplates.SoftException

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

### gui.Scaleform.framework.ScopeTemplates.WINDOW_VIEWED_MULTISCOPE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.framework.ScopeTemplates.MultipleScope"
}

### gui.Scaleform.framework.ScopeTemplates.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.framework.ScopeTemplates.GlobalScope — DECLARES_METHOD → gui.Scaleform.framework.ScopeTemplates.GlobalScope.getRecommendedScopeData (Runtime class dictionary)
- gui.Scaleform.framework.ScopeTemplates.GlobalScope — INHERITS → gui.Scaleform.framework.ScopeTemplates.SimpleScope (Runtime class __bases__)
- gui.Scaleform.framework.ScopeTemplates.MultipleScope — INHERITS → gui.Scaleform.framework.ScopeTemplates.SimpleScope (Runtime class __bases__)
- gui.Scaleform.framework.ScopeTemplates.SCOPE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.ScopeTemplates.SimpleScope — DECLARES_METHOD → gui.Scaleform.framework.ScopeTemplates.SimpleScope._setParentScope (Runtime class dictionary)
- gui.Scaleform.framework.ScopeTemplates.SimpleScope — DECLARES_METHOD → gui.Scaleform.framework.ScopeTemplates.SimpleScope.addDependencedScope (Runtime class dictionary)
- gui.Scaleform.framework.ScopeTemplates.SimpleScope — DECLARES_METHOD → gui.Scaleform.framework.ScopeTemplates.SimpleScope.getRecommendedScopeData (Runtime class dictionary)
- gui.Scaleform.framework.ScopeTemplates.SimpleScope — DECLARES_METHOD → gui.Scaleform.framework.ScopeTemplates.SimpleScope.getScopeType (Runtime class dictionary)
- gui.Scaleform.framework.ScopeTemplates.SimpleScope — DECLARES_METHOD → gui.Scaleform.framework.ScopeTemplates.SimpleScope.isInScope (Runtime class dictionary)
- gui.Scaleform.framework.ScopeTemplates.SimpleScope — DECLARES_METHOD → gui.Scaleform.framework.ScopeTemplates.SimpleScope.isOwnerFor (Runtime class dictionary)
- gui.Scaleform.framework.ScopeTemplates.SimpleScope — DECLARES_METHOD → gui.Scaleform.framework.ScopeTemplates.SimpleScope.searchOwnersFor (Runtime class dictionary)
- gui.Scaleform.framework.ScopeTemplates.SimpleScope — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.ScopeTemplates.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.framework.ScopeTemplates.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.ScopeTemplates — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.framework.ScopeTemplates.GlobalScope (Instance found in module global namespace)
- gui.Scaleform.framework.ScopeTemplates — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.framework.ScopeTemplates.MultipleScope (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:21Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 17 relationships.
