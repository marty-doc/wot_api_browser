# Static script analysis

- Source: scripts/client/gui/impl/lobby/clan_supply/info_view.py
- Source type: loose
- Package: 
- SHA-1: 0527a602b4108ef348547a0a8a2589ad943c4fc9
- Status: **SOURCE_PARSED**
- Module: info_view

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- InfoView — class (line 5)
  - Bases: WebView
- InfoView._COMMON_SOUND_SPACE — assignment (line 6)

## Imports and inheritance

- info_view -> gui.Scaleform.daapi.view.lobby.shared.web_view (IMPORTS, line 2)
- info_view -> gui.impl.lobby.clan_supply.sound_helper (IMPORTS, line 3)
- info_view.InfoView -> WebView (INHERITS, line 5)

## Function and method calls

- InfoView -> getInfoPageSoundSpace (line 6)

## Attribute access


## Control flow and exception handling


## Name references

- getInfoPageSoundSpace in InfoView (line 6)
