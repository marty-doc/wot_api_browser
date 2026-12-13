# Static script analysis

- Source: scripts/client/story_mode/gui/game_control/story_mode_fading_controller.py
- Source type: loose
- Package: 
- SHA-1: 51ce012e886ebaeafc56bb68fdbe2111b7df995c
- Status: **SOURCE_PARSED**
- Module: story_mode_fading_controller

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- StoryModeFadingCover — class (line 9)
  - Bases: DefaultFadingCover
- StoryModeFadingCover.__init__ — method (line 11)
  - Arguments: self
- StoryModeFadingController — class (line 15)
  - Bases: IStoryModeFadingController
- StoryModeFadingController.__init__ — method (line 17)
  - Arguments: self
- StoryModeFadingController.show — method (line 21)
  - Arguments: self; layerID
  - Decorators: Name(id='wg_async', ctx=Load())
- StoryModeFadingController.show.fadeManager — assignment (line 25)
- StoryModeFadingController.hide — method (line 29)
  - Arguments: self; layerID
  - Decorators: Name(id='wg_async', ctx=Load())
- StoryModeFadingController.hide.fadeManager — assignment (line 33)
- StoryModeFadingController.onDisconnected — method (line 37)
  - Arguments: self
- StoryModeFadingController.onAvatarBecomePlayer — method (line 40)
  - Arguments: self
- StoryModeFadingController.onAccountBecomePlayer — method (line 43)
  - Arguments: self
- StoryModeFadingController._hideImmediately — method (line 46)
  - Arguments: self
- StoryModeFadingController._getFadeManager — method (line 50)
  - Arguments: self; layerID
- StoryModeFadingController._getFadeManager.fadeManager — assignment (line 53)

## Imports and inheritance

- story_mode_fading_controller -> __future__ (IMPORTS, line 2)
- story_mode_fading_controller -> future.utils (IMPORTS, line 3)
- story_mode_fading_controller -> gui.impl.common.fade_manager (IMPORTS, line 4)
- story_mode_fading_controller -> story_mode.gui.story_mode_gui_constants (IMPORTS, line 5)
- story_mode_fading_controller -> story_mode.skeletons.story_mode_fading_controller (IMPORTS, line 6)
- story_mode_fading_controller -> wg_async (IMPORTS, line 7)
- story_mode_fading_controller.StoryModeFadingCover -> DefaultFadingCover (INHERITS, line 9)
- story_mode_fading_controller.StoryModeFadingController -> IStoryModeFadingController (INHERITS, line 15)

## Function and method calls

- StoryModeFadingCover.__init__ -> super().__init__ (line 12)
- StoryModeFadingCover.__init__ -> super (line 12)
- StoryModeFadingController.__init__ -> super().__init__ (line 18)
- StoryModeFadingController.__init__ -> super (line 18)
- StoryModeFadingController.show -> self._getFadeManager (line 25)
- StoryModeFadingController.show -> wg_await (line 27)
- StoryModeFadingController.show -> fadeManager.show (line 27)
- StoryModeFadingController.hide -> self._getFadeManager (line 33)
- StoryModeFadingController.hide -> wg_await (line 35)
- StoryModeFadingController.hide -> fadeManager.hide (line 35)
- StoryModeFadingController.onDisconnected -> self._hideImmediately (line 38)
- StoryModeFadingController.onAvatarBecomePlayer -> self._hideImmediately (line 41)
- StoryModeFadingController.onAccountBecomePlayer -> self._hideImmediately (line 44)
- StoryModeFadingController._hideImmediately -> viewvalues (line 47)
- StoryModeFadingController._hideImmediately -> fadeManager.hideImmediately (line 48)
- StoryModeFadingController._getFadeManager -> FadeManager (line 53)

## Attribute access

- super().__init__ [LOAD] (line 12)
- super().__init__ [LOAD] (line 18)
- self._managerByLayer [STORE] (line 19)
- self._getFadeManager [LOAD] (line 25)
- fadeManager.isAnimating [LOAD] (line 26)
- fadeManager.show [LOAD] (line 27)
- self._getFadeManager [LOAD] (line 33)
- fadeManager.isAnimating [LOAD] (line 34)
- fadeManager.hide [LOAD] (line 35)
- self._hideImmediately [LOAD] (line 38)
- self._hideImmediately [LOAD] (line 41)
- self._hideImmediately [LOAD] (line 44)
- self._managerByLayer [LOAD] (line 47)
- fadeManager.hideImmediately [LOAD] (line 48)
- self._managerByLayer [LOAD] (line 51)
- self._managerByLayer [LOAD] (line 52)
- self._managerByLayer [LOAD] (line 54)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in StoryModeFadingController.__init__ (line 19)
- IF in StoryModeFadingController.show (line 23)
- RETURN in StoryModeFadingController.show (line 24)
- IF in StoryModeFadingController.show (line 26)
- YIELD in StoryModeFadingController.show (line 27)
- IF in StoryModeFadingController.hide (line 31)
- RETURN in StoryModeFadingController.hide (line 32)
- IF in StoryModeFadingController.hide (line 34)
- YIELD in StoryModeFadingController.hide (line 35)
- FOR in StoryModeFadingController._hideImmediately (line 47)
- IF in StoryModeFadingController._getFadeManager (line 51)
- RETURN in StoryModeFadingController._getFadeManager (line 52)
- RETURN in StoryModeFadingController._getFadeManager (line 55)

## Name references

- super in StoryModeFadingCover.__init__ (line 12)
- StoryModeFadingCover in StoryModeFadingCover.__init__ (line 12)
- self in StoryModeFadingCover.__init__ (line 12)
- STORY_MODE_FADE_IN_DURATION in StoryModeFadingCover.__init__ (line 12)
- STORY_MODE_FADE_OUT_DURATION in StoryModeFadingCover.__init__ (line 12)
- super in StoryModeFadingController.__init__ (line 18)
- StoryModeFadingController in StoryModeFadingController.__init__ (line 18)
- self in StoryModeFadingController.__init__ (line 18)
- self in StoryModeFadingController.__init__ (line 19)
- IS_STORY_MODE_FADE_IN_OUT_ON in StoryModeFadingController.show (line 23)
- self in StoryModeFadingController.show (line 25)
- layerID in StoryModeFadingController.show (line 25)
- fadeManager in StoryModeFadingController.show (line 26)
- wg_await in StoryModeFadingController.show (line 27)
- fadeManager in StoryModeFadingController.show (line 27)
- IS_STORY_MODE_FADE_IN_OUT_ON in StoryModeFadingController.hide (line 31)
- self in StoryModeFadingController.hide (line 33)
- layerID in StoryModeFadingController.hide (line 33)
- fadeManager in StoryModeFadingController.hide (line 34)
- wg_await in StoryModeFadingController.hide (line 35)
- fadeManager in StoryModeFadingController.hide (line 35)
- self in StoryModeFadingController.onDisconnected (line 38)
- self in StoryModeFadingController.onAvatarBecomePlayer (line 41)
- self in StoryModeFadingController.onAccountBecomePlayer (line 44)
- viewvalues in StoryModeFadingController._hideImmediately (line 47)
- self in StoryModeFadingController._hideImmediately (line 47)
- fadeManager in StoryModeFadingController._hideImmediately (line 48)
- layerID in StoryModeFadingController._getFadeManager (line 51)
- self in StoryModeFadingController._getFadeManager (line 51)
- self in StoryModeFadingController._getFadeManager (line 52)
- layerID in StoryModeFadingController._getFadeManager (line 52)
- FadeManager in StoryModeFadingController._getFadeManager (line 53)
- layerID in StoryModeFadingController._getFadeManager (line 53)
- StoryModeFadingCover in StoryModeFadingController._getFadeManager (line 53)
- self in StoryModeFadingController._getFadeManager (line 54)
- layerID in StoryModeFadingController._getFadeManager (line 54)
- fadeManager in StoryModeFadingController._getFadeManager (line 54)
- fadeManager in StoryModeFadingController._getFadeManager (line 55)
