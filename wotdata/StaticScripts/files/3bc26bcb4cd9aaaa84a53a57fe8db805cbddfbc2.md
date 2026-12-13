# Static script analysis

- Source: scripts/client/gui/impl/lobby/mapbox/mapbox_info_overlay.py
- Source type: loose
- Package: 
- SHA-1: 965039b388e30cfe8bf3c9aef4c868e6b9ca08d6
- Status: **SOURCE_PARSED**
- Module: mapbox_info_overlay

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- MapBoxInfoOverlay — class (line 5)
  - Bases: WebView
- MapBoxInfoOverlay._COMMON_SOUND_SPACE — assignment (line 6)

## Imports and inheritance

- mapbox_info_overlay -> gui.Scaleform.daapi.view.lobby.shared.web_view (IMPORTS, line 2)
- mapbox_info_overlay -> gui.impl.lobby.mapbox.sound (IMPORTS, line 3)
- mapbox_info_overlay.MapBoxInfoOverlay -> WebView (INHERITS, line 5)

## Function and method calls

- MapBoxInfoOverlay -> getMapboxViewSoundSpace (line 6)

## Attribute access


## Control flow and exception handling


## Name references

- getMapboxViewSoundSpace in MapBoxInfoOverlay (line 6)
