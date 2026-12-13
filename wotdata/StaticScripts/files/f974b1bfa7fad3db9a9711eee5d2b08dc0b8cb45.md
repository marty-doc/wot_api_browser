# Static script analysis

- Source: scripts/client/event_platform/gui/view/battle/__init__.py
- Source type: loose
- Package: 
- SHA-1: 599f51899911a8a3ec4e50b09979354ca52bfaf8
- Status: **SOURCE_PARSED**
- Module: __init__

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- __all__ — assignment (line 7)
- getContextMenuHandlers — function (line 9)
- getViewSettings — function (line 13)
- getBusinessHandlers — function (line 17)

## Imports and inheritance

- __init__ -> __future__ (IMPORTS, line 2)
- __init__ -> frameworks.wulf (IMPORTS, line 3)
- __init__ -> gui.Scaleform.daapi.settings.views (IMPORTS, line 4)
- __init__ -> event_platform.gui.impl.event_battle_page (IMPORTS, line 5)
- __init__ -> gui.Scaleform.framework (IMPORTS, line 6)

## Function and method calls

- getViewSettings -> ViewSettings (line 14)

## Attribute access

- VIEW_ALIAS.CLASSIC_BATTLE_PAGE [LOAD] (line 14)
- WindowLayer.VIEW [LOAD] (line 14)
- ScopeTemplates.DEFAULT_SCOPE [LOAD] (line 14)

## Control flow and exception handling

- RETURN in getContextMenuHandlers (line 10)
- RETURN in getViewSettings (line 14)
- RETURN in getBusinessHandlers (line 18)

## Name references

- ViewSettings in getViewSettings (line 14)
- VIEW_ALIAS in getViewSettings (line 14)
- EventBattlePage in getViewSettings (line 14)
- WindowLayer in getViewSettings (line 14)
- None in getViewSettings (line 14)
- ScopeTemplates in getViewSettings (line 14)
