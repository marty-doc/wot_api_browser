# Static script analysis

- Source: scripts/client/server_side_replay/gui/Scaleform/__init__.py
- Source type: loose
- Package: 
- SHA-1: 98a0dfc099c5abf3e80f21553395e6e4010fdcc9
- Status: **SOURCE_PARSED**
- Module: __init__

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- isSsrPlayEnabled — function (line 8)
  - Arguments: itemsCache
  - Defaults: Name(id='None', ctx=Load())
  - Decorators: Call(func=Attribute(value=Name(id='dependency', ctx=Load()), attr='replace_none_kwargs', ctx=Load()), args=[], keywords=[keyword(arg='itemsCache', value=Name(id='IItemsCache', ctx=Load()))], starargs=None, kwargs=None)
- registerMainMenuEntries — function (line 13)
- registerMainMenuEntries.menuItems — assignment (line 16)

## Imports and inheritance

- __init__ -> __future__ (IMPORTS, line 2)
- __init__ -> server_side_replay.gui.shared.event_dispatcher (IMPORTS, line 3)
- __init__ -> gui.shared.system_factory (IMPORTS, line 4)
- __init__ -> helpers (IMPORTS, line 5)
- __init__ -> skeletons.gui.shared (IMPORTS, line 6)
- __init__ -> gui.impl.gen.view_models.views.lobby.hangar.main_menu_model (IMPORTS, line 14)
- __init__ -> gui.impl.lobby.hangar.presenters.utils (IMPORTS, line 15)

## Function and method calls

- registerMainMenuEntries -> MenuItemEntry (line 16)
- registerMainMenuEntries -> registerMenuItems (line 17)

## Attribute access

- itemsCache.items.stats.isSsrPlayEnabled [LOAD] (line 10)
- itemsCache.items.stats [LOAD] (line 10)
- itemsCache.items [LOAD] (line 10)
- MainMenuModel.REPLAYS [LOAD] (line 16)

## Control flow and exception handling

- RETURN in isSsrPlayEnabled (line 10)

## Name references

- itemsCache in isSsrPlayEnabled (line 10)
- MainMenuModel in registerMainMenuEntries (line 16)
- MenuItemEntry in registerMainMenuEntries (line 16)
- showReplays in registerMainMenuEntries (line 16)
- isSsrPlayEnabled in registerMainMenuEntries (line 16)
- isSsrPlayEnabled in registerMainMenuEntries (line 16)
- registerMenuItems in registerMainMenuEntries (line 17)
- menuItems in registerMainMenuEntries (line 17)
