# Static script analysis

- Source: scripts/client/server_side_replay/gui/Scaleform/__init__.pyc
- Source type: loose
- Package: 
- SHA-1: 59ad7ceb6bbf4455cf31321874787f278bd8090a
- Status: **BYTECODE_DECOMPILED**
- Module: __init__

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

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
