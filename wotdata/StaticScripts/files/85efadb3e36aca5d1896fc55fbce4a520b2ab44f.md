# Static script analysis

- Source: scripts/client/gui/game_control/fading_controller.py
- Source type: loose
- Package: 
- SHA-1: 968426759055c728f34528f18353beb5135d178f
- Status: **SOURCE_PARSED**
- Module: fading_controller

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- FadingController — class (line 8)
  - Bases: IFadingController
- FadingController.__init__ — method (line 10)
  - Arguments: self
- FadingController.show — method (line 14)
  - Arguments: self; layerID
  - Decorators: Name(id='wg_async', ctx=Load())
- FadingController.show.fadeManager — assignment (line 16)
- FadingController.hide — method (line 20)
  - Arguments: self; layerID
  - Decorators: Name(id='wg_async', ctx=Load())
- FadingController.hide.fadeManager — assignment (line 22)
- FadingController.onDisconnected — method (line 26)
  - Arguments: self
- FadingController.onAvatarBecomePlayer — method (line 29)
  - Arguments: self
- FadingController.onAccountBecomePlayer — method (line 32)
  - Arguments: self
- FadingController._hideImmediately — method (line 35)
  - Arguments: self
- FadingController._getFadeManager — method (line 39)
  - Arguments: self; layerID
- FadingController._getFadeManager.fadeManager — assignment (line 42)

## Imports and inheritance

- fading_controller -> __future__ (IMPORTS, line 2)
- fading_controller -> future.utils (IMPORTS, line 3)
- fading_controller -> gui.impl.common.fade_manager (IMPORTS, line 4)
- fading_controller -> wg_async (IMPORTS, line 5)
- fading_controller -> skeletons.gui.game_control (IMPORTS, line 6)
- fading_controller.FadingController -> IFadingController (INHERITS, line 8)

## Function and method calls

- FadingController.__init__ -> super().__init__ (line 11)
- FadingController.__init__ -> super (line 11)
- FadingController.show -> self._getFadeManager (line 16)
- FadingController.show -> wg_await (line 18)
- FadingController.show -> fadeManager.show (line 18)
- FadingController.hide -> self._getFadeManager (line 22)
- FadingController.hide -> wg_await (line 24)
- FadingController.hide -> fadeManager.hide (line 24)
- FadingController.onDisconnected -> self._hideImmediately (line 27)
- FadingController.onAvatarBecomePlayer -> self._hideImmediately (line 30)
- FadingController.onAccountBecomePlayer -> self._hideImmediately (line 33)
- FadingController._hideImmediately -> viewvalues (line 36)
- FadingController._hideImmediately -> fadeManager.hideImmediately (line 37)
- FadingController._getFadeManager -> FadeManager (line 42)

## Attribute access

- super().__init__ [LOAD] (line 11)
- self._managerByLayer [STORE] (line 12)
- self._getFadeManager [LOAD] (line 16)
- fadeManager.isAnimating [LOAD] (line 17)
- fadeManager.show [LOAD] (line 18)
- self._getFadeManager [LOAD] (line 22)
- fadeManager.isAnimating [LOAD] (line 23)
- fadeManager.hide [LOAD] (line 24)
- self._hideImmediately [LOAD] (line 27)
- self._hideImmediately [LOAD] (line 30)
- self._hideImmediately [LOAD] (line 33)
- self._managerByLayer [LOAD] (line 36)
- fadeManager.hideImmediately [LOAD] (line 37)
- self._managerByLayer [LOAD] (line 40)
- self._managerByLayer [LOAD] (line 41)
- self._managerByLayer [LOAD] (line 43)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in FadingController.__init__ (line 12)
- IF in FadingController.show (line 17)
- YIELD in FadingController.show (line 18)
- IF in FadingController.hide (line 23)
- YIELD in FadingController.hide (line 24)
- FOR in FadingController._hideImmediately (line 36)
- IF in FadingController._getFadeManager (line 40)
- RETURN in FadingController._getFadeManager (line 41)
- RETURN in FadingController._getFadeManager (line 44)

## Name references

- super in FadingController.__init__ (line 11)
- FadingController in FadingController.__init__ (line 11)
- self in FadingController.__init__ (line 11)
- self in FadingController.__init__ (line 12)
- self in FadingController.show (line 16)
- layerID in FadingController.show (line 16)
- fadeManager in FadingController.show (line 17)
- wg_await in FadingController.show (line 18)
- fadeManager in FadingController.show (line 18)
- self in FadingController.hide (line 22)
- layerID in FadingController.hide (line 22)
- fadeManager in FadingController.hide (line 23)
- wg_await in FadingController.hide (line 24)
- fadeManager in FadingController.hide (line 24)
- self in FadingController.onDisconnected (line 27)
- self in FadingController.onAvatarBecomePlayer (line 30)
- self in FadingController.onAccountBecomePlayer (line 33)
- viewvalues in FadingController._hideImmediately (line 36)
- self in FadingController._hideImmediately (line 36)
- fadeManager in FadingController._hideImmediately (line 37)
- layerID in FadingController._getFadeManager (line 40)
- self in FadingController._getFadeManager (line 40)
- self in FadingController._getFadeManager (line 41)
- layerID in FadingController._getFadeManager (line 41)
- FadeManager in FadingController._getFadeManager (line 42)
- layerID in FadingController._getFadeManager (line 42)
- DefaultFadingCover in FadingController._getFadeManager (line 42)
- self in FadingController._getFadeManager (line 43)
- layerID in FadingController._getFadeManager (line 43)
- fadeManager in FadingController._getFadeManager (line 43)
- fadeManager in FadingController._getFadeManager (line 44)
