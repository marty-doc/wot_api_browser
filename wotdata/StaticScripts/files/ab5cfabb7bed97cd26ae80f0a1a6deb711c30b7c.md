# Static script analysis

- Source: scripts/client/gui/impl/lobby/veh_post_progression/post_progression_intro.py
- Source type: loose
- Package: 
- SHA-1: 93fab74d99879a4474104faa7631a272fe215048
- Status: **SOURCE_PARSED**
- Module: post_progression_intro

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- getPostProgressionIntroWindowProc — function (line 10)
- getPostProgressionInfoWindowProc — function (line 14)

## Imports and inheritance

- post_progression_intro -> __future__ (IMPORTS, line 2)
- post_progression_intro -> typing (IMPORTS, line 3)
- post_progression_intro -> account_helpers.settings_core.ServerSettingsManager (IMPORTS, line 4)
- post_progression_intro -> gui.impl.gen (IMPORTS, line 5)
- post_progression_intro -> gui.impl.lobby.common.info_view (IMPORTS, line 6)
- post_progression_intro -> gui.impl.lobby.common.info_view (IMPORTS, line 8)

## Function and method calls

- getPostProgressionIntroWindowProc -> getInfoWindowProc (line 11)
- getPostProgressionIntroWindowProc -> R.views.lobby.veh_post_progression.PostProgressionIntro (line 11)
- getPostProgressionInfoWindowProc -> getInfoWindowProc (line 15)
- getPostProgressionInfoWindowProc -> R.views.lobby.veh_post_progression.PostProgressionInfo (line 15)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 7)
- R.views.lobby.veh_post_progression.PostProgressionIntro [LOAD] (line 11)
- R.views.lobby.veh_post_progression [LOAD] (line 11)
- R.views.lobby [LOAD] (line 11)
- R.views [LOAD] (line 11)
- UI_STORAGE_KEYS.POST_PROGRESSION_INTRO_SHOWN [LOAD] (line 11)
- R.views.lobby.veh_post_progression.PostProgressionInfo [LOAD] (line 15)
- R.views.lobby.veh_post_progression [LOAD] (line 15)
- R.views.lobby [LOAD] (line 15)
- R.views [LOAD] (line 15)

## Control flow and exception handling

- IF in post_progression_intro (line 7)
- RETURN in getPostProgressionIntroWindowProc (line 11)
- RETURN in getPostProgressionInfoWindowProc (line 15)

## Name references

- typing in post_progression_intro (line 7)
- getInfoWindowProc in getPostProgressionIntroWindowProc (line 11)
- R in getPostProgressionIntroWindowProc (line 11)
- UI_STORAGE_KEYS in getPostProgressionIntroWindowProc (line 11)
- getInfoWindowProc in getPostProgressionInfoWindowProc (line 15)
- R in getPostProgressionInfoWindowProc (line 15)
