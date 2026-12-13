# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/ProfileAchievementSectionMeta.py
- Source type: loose
- Package: 
- SHA-1: bb51f5b3aa8a85ea817bc3e54eefddff07bd69fd
- Status: **SOURCE_PARSED**
- Module: ProfileAchievementSectionMeta

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ProfileAchievementSectionMeta — class (line 4)
  - Bases: ProfileSection
- ProfileAchievementSectionMeta.as_setRareAchievementDataS — method (line 6)
  - Arguments: self; rareID; rareIconId

## Imports and inheritance

- ProfileAchievementSectionMeta -> gui.Scaleform.daapi.view.lobby.profile.ProfileSection (IMPORTS, line 2)
- ProfileAchievementSectionMeta.ProfileAchievementSectionMeta -> ProfileSection (INHERITS, line 4)

## Function and method calls

- ProfileAchievementSectionMeta.as_setRareAchievementDataS -> self._isDAAPIInited (line 7)
- ProfileAchievementSectionMeta.as_setRareAchievementDataS -> self.flashObject.as_setRareAchievementData (line 8)

## Attribute access

- self._isDAAPIInited [LOAD] (line 7)
- self.flashObject.as_setRareAchievementData [LOAD] (line 8)
- self.flashObject [LOAD] (line 8)

## Control flow and exception handling

- IF in ProfileAchievementSectionMeta.as_setRareAchievementDataS (line 7)
- RETURN in ProfileAchievementSectionMeta.as_setRareAchievementDataS (line 8)

## Name references

- self in ProfileAchievementSectionMeta.as_setRareAchievementDataS (line 7)
- self in ProfileAchievementSectionMeta.as_setRareAchievementDataS (line 8)
- rareID in ProfileAchievementSectionMeta.as_setRareAchievementDataS (line 8)
- rareIconId in ProfileAchievementSectionMeta.as_setRareAchievementDataS (line 8)
