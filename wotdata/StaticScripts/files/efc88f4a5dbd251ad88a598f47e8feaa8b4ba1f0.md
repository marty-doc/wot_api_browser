# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_popover.py
- Source type: loose
- Package: 
- SHA-1: efcf58c4f19bf5971d2a1acbf05c93ca149a08cf
- Status: **SOURCE_PARSED**
- Module: acoustic_popover

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- AcousticPopover — class (line 10)
  - Bases: AcousticPopoverMeta
- AcousticPopover.__init__ — method (line 12)
  - Arguments: self; ctx
  - Defaults: Name(id='None', ctx=Load())
- AcousticPopover.setEnabled — method (line 20)
  - Arguments: self; isEnabled
- AcousticPopover.setItemsSelected — method (line 23)
  - Arguments: self; speakerIDs
- AcousticPopover.setItemsPlay — method (line 26)
  - Arguments: self; speakerIDs
- AcousticPopover.setPauseEnabled — method (line 29)
  - Arguments: self; isEnabled
- AcousticPopover.setPlayEnabled — method (line 32)
  - Arguments: self; isEnabled
- AcousticPopover.onActionStart — method (line 35)
  - Arguments: self; actionID
- AcousticPopover.onSpeakerClick — method (line 49)
  - Arguments: self; speakerID
- AcousticPopover._populate — method (line 56)
  - Arguments: self
- AcousticPopover.as_disposeS — method (line 64)
  - Arguments: self

## Imports and inheritance

- acoustic_popover -> __future__ (IMPORTS, line 2)
- acoustic_popover -> debug_utils (IMPORTS, line 3)
- acoustic_popover -> gui.Scaleform.daapi.view.common.settings (IMPORTS, line 4)
- acoustic_popover -> gui.Scaleform.daapi.view.meta.AcousticPopoverMeta (IMPORTS, line 5)
- acoustic_popover -> gui.Scaleform.genConsts.ACOUSTICS (IMPORTS, line 6)
- acoustic_popover -> gui.Scaleform.locale.SETTINGS (IMPORTS, line 7)
- acoustic_popover -> helpers.i18n (IMPORTS, line 8)
- acoustic_popover.AcousticPopover -> AcousticPopoverMeta (INHERITS, line 10)

## Function and method calls

- AcousticPopover.__init__ -> super().__init__ (line 13)
- AcousticPopover.__init__ -> super (line 13)
- AcousticPopover.__init__ -> UserWarning (line 15)
- AcousticPopover.__init__ -> ctx.get (line 16)
- AcousticPopover.__init__ -> acoustic_presets.createPlayer (line 17)
- AcousticPopover.setEnabled -> self.as_setEnableS (line 21)
- AcousticPopover.setItemsSelected -> self.as_onItemSelectS (line 24)
- AcousticPopover.setItemsPlay -> self.as_onItemPlayS (line 27)
- AcousticPopover.setPauseEnabled -> self.as_updateBtnEnabledS (line 30)
- AcousticPopover.setPlayEnabled -> self.as_updateBtnEnabledS (line 33)
- AcousticPopover.onActionStart -> self.__player.play (line 38)
- AcousticPopover.onActionStart -> self.__player.pause (line 40)
- AcousticPopover.onActionStart -> self.__player.reset (line 42)
- AcousticPopover.onActionStart -> LOG_ERROR (line 44)
- AcousticPopover.onActionStart -> LOG_ERROR (line 46)
- AcousticPopover.onSpeakerClick -> self.__player.click (line 51)
- AcousticPopover.onSpeakerClick -> LOG_ERROR (line 53)
- AcousticPopover._populate -> super()._populate (line 57)
- AcousticPopover._populate -> super (line 57)
- AcousticPopover._populate -> self.as_setDataS (line 58)
- AcousticPopover._populate -> makeString (line 58)
- AcousticPopover._populate -> makeString (line 58)
- AcousticPopover._populate -> SETTINGS.sounds_acoustictype (line 58)
- AcousticPopover._populate -> format (line 58)
- AcousticPopover._populate -> self.__player.setupInitState (line 61)
- AcousticPopover.as_disposeS -> self.__player.clear (line 66)
- AcousticPopover.as_disposeS -> super().as_disposeS (line 67)
- AcousticPopover.as_disposeS -> super (line 67)

## Attribute access

- super().__init__ [LOAD] (line 13)
- self.__acousticType [STORE] (line 16)
- ctx.get [LOAD] (line 16)
- ACOUSTICS.TYPE_ACOUSTIC_20 [LOAD] (line 16)
- self.__player [STORE] (line 17)
- acoustic_presets.createPlayer [LOAD] (line 17)
- self.__acousticType [LOAD] (line 17)
- self.as_setEnableS [LOAD] (line 21)
- self.as_onItemSelectS [LOAD] (line 24)
- self.as_onItemPlayS [LOAD] (line 27)
- self.as_updateBtnEnabledS [LOAD] (line 30)
- ACOUSTICS.ACTION_PAUSE [LOAD] (line 30)
- self.as_updateBtnEnabledS [LOAD] (line 33)
- ACOUSTICS.ACTION_PLAY [LOAD] (line 33)
- self.__player [LOAD] (line 36)
- ACOUSTICS.ACTION_PLAY [LOAD] (line 37)
- self.__player.play [LOAD] (line 38)
- self.__player [LOAD] (line 38)
- ACOUSTICS.ACTION_PAUSE [LOAD] (line 39)
- self.__player.pause [LOAD] (line 40)
- self.__player [LOAD] (line 40)
- ACOUSTICS.ACTION_REPEAT [LOAD] (line 41)
- self.__player.reset [LOAD] (line 42)
- self.__player [LOAD] (line 42)
- self.__player [LOAD] (line 50)
- self.__player.click [LOAD] (line 51)
- self.__player [LOAD] (line 51)
- super()._populate [LOAD] (line 57)
- self.as_setDataS [LOAD] (line 58)
- SETTINGS.SOUNDS_ACOUSTICTYPE_POPOVER_TITLE [LOAD] (line 58)
- SETTINGS.sounds_acoustictype [LOAD] (line 58)
- format [LOAD] (line 58)
- self.__acousticType [LOAD] (line 58)
- self.__acousticType [LOAD] (line 59)
- self.__player [LOAD] (line 60)
- self.__player.setupInitState [LOAD] (line 61)
- self.__player [LOAD] (line 61)
- self.__player [LOAD] (line 65)
- self.__player.clear [LOAD] (line 66)
- self.__player [LOAD] (line 66)
- super().as_disposeS [LOAD] (line 67)

## Control flow and exception handling

- IF in AcousticPopover.__init__ (line 14)
- RAISE in AcousticPopover.__init__ (line 15)
- ATTRIBUTE_ASSIGNMENT in AcousticPopover.__init__ (line 16)
- ATTRIBUTE_ASSIGNMENT in AcousticPopover.__init__ (line 17)
- RETURN in AcousticPopover.__init__ (line 18)
- IF in AcousticPopover.onActionStart (line 36)
- IF in AcousticPopover.onActionStart (line 37)
- IF in AcousticPopover.onActionStart (line 39)
- IF in AcousticPopover.onActionStart (line 41)
- RETURN in AcousticPopover.onActionStart (line 47)
- IF in AcousticPopover.onSpeakerClick (line 50)
- RETURN in AcousticPopover.onSpeakerClick (line 54)
- IF in AcousticPopover._populate (line 60)
- RETURN in AcousticPopover._populate (line 62)
- IF in AcousticPopover.as_disposeS (line 65)
- RETURN in AcousticPopover.as_disposeS (line 68)

## Name references

- super in AcousticPopover.__init__ (line 13)
- AcousticPopover in AcousticPopover.__init__ (line 13)
- self in AcousticPopover.__init__ (line 13)
- ctx in AcousticPopover.__init__ (line 13)
- ctx in AcousticPopover.__init__ (line 14)
- None in AcousticPopover.__init__ (line 14)
- UserWarning in AcousticPopover.__init__ (line 15)
- self in AcousticPopover.__init__ (line 16)
- ctx in AcousticPopover.__init__ (line 16)
- ACOUSTICS in AcousticPopover.__init__ (line 16)
- self in AcousticPopover.__init__ (line 17)
- acoustic_presets in AcousticPopover.__init__ (line 17)
- self in AcousticPopover.__init__ (line 17)
- self in AcousticPopover.__init__ (line 17)
- self in AcousticPopover.setEnabled (line 21)
- isEnabled in AcousticPopover.setEnabled (line 21)
- self in AcousticPopover.setItemsSelected (line 24)
- speakerIDs in AcousticPopover.setItemsSelected (line 24)
- self in AcousticPopover.setItemsPlay (line 27)
- speakerIDs in AcousticPopover.setItemsPlay (line 27)
- self in AcousticPopover.setPauseEnabled (line 30)
- ACOUSTICS in AcousticPopover.setPauseEnabled (line 30)
- isEnabled in AcousticPopover.setPauseEnabled (line 30)
- self in AcousticPopover.setPlayEnabled (line 33)
- ACOUSTICS in AcousticPopover.setPlayEnabled (line 33)
- isEnabled in AcousticPopover.setPlayEnabled (line 33)
- self in AcousticPopover.onActionStart (line 36)
- None in AcousticPopover.onActionStart (line 36)
- actionID in AcousticPopover.onActionStart (line 37)
- ACOUSTICS in AcousticPopover.onActionStart (line 37)
- self in AcousticPopover.onActionStart (line 38)
- actionID in AcousticPopover.onActionStart (line 39)
- ACOUSTICS in AcousticPopover.onActionStart (line 39)
- self in AcousticPopover.onActionStart (line 40)
- actionID in AcousticPopover.onActionStart (line 41)
- ACOUSTICS in AcousticPopover.onActionStart (line 41)
- self in AcousticPopover.onActionStart (line 42)
- LOG_ERROR in AcousticPopover.onActionStart (line 44)
- actionID in AcousticPopover.onActionStart (line 44)
- LOG_ERROR in AcousticPopover.onActionStart (line 46)
- self in AcousticPopover.onSpeakerClick (line 50)
- None in AcousticPopover.onSpeakerClick (line 50)
- self in AcousticPopover.onSpeakerClick (line 51)
- speakerID in AcousticPopover.onSpeakerClick (line 51)
- LOG_ERROR in AcousticPopover.onSpeakerClick (line 53)
- super in AcousticPopover._populate (line 57)
- AcousticPopover in AcousticPopover._populate (line 57)
- self in AcousticPopover._populate (line 57)
- self in AcousticPopover._populate (line 58)
- makeString in AcousticPopover._populate (line 58)
- SETTINGS in AcousticPopover._populate (line 58)
- makeString in AcousticPopover._populate (line 58)
- SETTINGS in AcousticPopover._populate (line 58)
- self in AcousticPopover._populate (line 58)
- self in AcousticPopover._populate (line 59)
- self in AcousticPopover._populate (line 60)
- None in AcousticPopover._populate (line 60)
- self in AcousticPopover._populate (line 61)
- self in AcousticPopover.as_disposeS (line 65)
- None in AcousticPopover.as_disposeS (line 65)
- self in AcousticPopover.as_disposeS (line 66)
- super in AcousticPopover.as_disposeS (line 67)
- AcousticPopover in AcousticPopover.as_disposeS (line 67)
- self in AcousticPopover.as_disposeS (line 67)
