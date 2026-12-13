# Static script analysis

- Source: scripts/client/last_stand/skeletons/ls_quests_ui_cache.py
- Source type: loose
- Package: 
- SHA-1: 88bedd987d7169fb18ce1936c4b692abcd7b2a2f
- Status: **SOURCE_PARSED**
- Module: ls_quests_ui_cache

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ILSQuestsUICache — class (line 10)
  - Bases: IGameController
- ILSQuestsUICache.onCacheUpdated — assignment (line 11)
- ILSQuestsUICache.onSyncCompleted — assignment (line 12)
- ILSQuestsUICache.getQuests — method (line 14)
  - Arguments: self; filterFunc
  - Defaults: Name(id='None', ctx=Load())

## Imports and inheritance

- ls_quests_ui_cache -> __future__ (IMPORTS, line 2)
- ls_quests_ui_cache -> typing (IMPORTS, line 3)
- ls_quests_ui_cache -> skeletons.gui.game_control (IMPORTS, line 4)
- ls_quests_ui_cache -> Event (IMPORTS, line 6)
- ls_quests_ui_cache -> gui.server_events.event_items (IMPORTS, line 7)
- ls_quests_ui_cache -> typing (IMPORTS, line 8)
- ls_quests_ui_cache.ILSQuestsUICache -> IGameController (INHERITS, line 10)

## Function and method calls


## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 5)

## Control flow and exception handling

- IF in ls_quests_ui_cache (line 5)
- RAISE in ILSQuestsUICache.getQuests (line 15)

## Name references

- typing in ls_quests_ui_cache (line 5)
- None in ILSQuestsUICache (line 11)
- None in ILSQuestsUICache (line 12)
- NotImplementedError in ILSQuestsUICache.getQuests (line 15)
