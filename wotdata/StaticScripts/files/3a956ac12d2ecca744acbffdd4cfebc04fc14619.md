# Static script analysis

- Source: scripts/client/story_mode/gui/scaleform/daapi/view/meta/StoryModePenetrationPanelMeta.py
- Source type: loose
- Package: 
- SHA-1: c8d1537a9fcb24ba73af328b500cc9980ee0a9db
- Status: **SOURCE_PARSED**
- Module: StoryModePenetrationPanelMeta

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- StoryModePenetrationPanelMeta — class (line 4)
  - Bases: BaseDAAPIComponent
- StoryModePenetrationPanelMeta.as_setPenetrationS — method (line 6)
  - Arguments: self; penetrationType; isPurple

## Imports and inheritance

- StoryModePenetrationPanelMeta -> gui.Scaleform.framework.entities.BaseDAAPIComponent (IMPORTS, line 2)
- StoryModePenetrationPanelMeta.StoryModePenetrationPanelMeta -> BaseDAAPIComponent (INHERITS, line 4)

## Function and method calls

- StoryModePenetrationPanelMeta.as_setPenetrationS -> self._isDAAPIInited (line 7)
- StoryModePenetrationPanelMeta.as_setPenetrationS -> self.flashObject.as_setPenetration (line 8)

## Attribute access

- self._isDAAPIInited [LOAD] (line 7)
- self.flashObject.as_setPenetration [LOAD] (line 8)
- self.flashObject [LOAD] (line 8)

## Control flow and exception handling

- IF in StoryModePenetrationPanelMeta.as_setPenetrationS (line 7)
- RETURN in StoryModePenetrationPanelMeta.as_setPenetrationS (line 8)

## Name references

- self in StoryModePenetrationPanelMeta.as_setPenetrationS (line 7)
- self in StoryModePenetrationPanelMeta.as_setPenetrationS (line 8)
- penetrationType in StoryModePenetrationPanelMeta.as_setPenetrationS (line 8)
- isPurple in StoryModePenetrationPanelMeta.as_setPenetrationS (line 8)
