# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/intro_presenter.pyc
- Source type: loose
- Package: 
- SHA-1: 533f7076a09a33c69bc21a46e3aa94dab23794f1
- Status: **BYTECODE_DECOMPILED**
- Module: intro_presenter

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- IntroPresenter — class (line 12)
  - Bases: ViewComponent
- IntroPresenter.__hoController — assignment (line 13)
- IntroPresenter.__winbackController — assignment (line 14)
- IntroPresenter.__init__ — method (line 16)
  - Arguments: self
- IntroPresenter._onLoading — method (line 19)
  - Arguments: self
- IntroPresenter._getEvents — method (line 23)
  - Arguments: self
- IntroPresenter.__update — method (line 26)
  - Arguments: self

## Imports and inheritance

- intro_presenter -> __future__ (IMPORTS, line 2)
- intro_presenter -> frameworks.wulf (IMPORTS, line 3)
- intro_presenter -> helpers (IMPORTS, line 4)
- intro_presenter -> account_helpers.AccountSettings (IMPORTS, line 5)
- intro_presenter -> gui.impl.pub.view_component (IMPORTS, line 6)
- intro_presenter -> holiday_ops.skeletons.game_control (IMPORTS, line 7)
- intro_presenter -> holiday_ops.helpers.holiday_ops_helper (IMPORTS, line 8)
- intro_presenter -> holiday_ops.gui.shared.event_dispatcher (IMPORTS, line 9)
- intro_presenter -> skeletons.gui.game_control (IMPORTS, line 10)
- intro_presenter.IntroPresenter -> ViewComponent (INHERITS, line 12)

## Function and method calls

- IntroPresenter -> dependency.descriptor (line 13)
- IntroPresenter -> dependency.descriptor (line 14)
- IntroPresenter.__init__ -> super().__init__ (line 17)
- IntroPresenter.__init__ -> super (line 17)
- IntroPresenter._onLoading -> super()._onLoading (line 20)
- IntroPresenter._onLoading -> super (line 20)
- IntroPresenter._onLoading -> self.__update (line 21)
- IntroPresenter.__update -> self.__hoController.isEnabled (line 27)
- IntroPresenter.__update -> getHolidayOpsSetting (line 27)
- IntroPresenter.__update -> self.__winbackController.isProgressionAvailable (line 27)
- IntroPresenter.__update -> showHOResourcesIntro (line 28)
- IntroPresenter.__update -> setHolidayOpsSetting (line 29)

## Attribute access

- dependency.descriptor [LOAD] (line 13)
- dependency.descriptor [LOAD] (line 14)
- super().__init__ [LOAD] (line 17)
- super()._onLoading [LOAD] (line 20)
- self.__update [LOAD] (line 21)
- self.__hoController.onStateChanged [LOAD] (line 24)
- self.__hoController [LOAD] (line 24)
- self.__update [LOAD] (line 24)
- self.__hoController.isEnabled [LOAD] (line 27)
- self.__hoController [LOAD] (line 27)
- HolidayOps.HO_DAILY_QUESTS_VISITED [LOAD] (line 27)
- self.__winbackController.isProgressionAvailable [LOAD] (line 27)
- self.__winbackController [LOAD] (line 27)
- HolidayOps.HO_DAILY_QUESTS_VISITED [LOAD] (line 29)

## Control flow and exception handling

- RETURN in IntroPresenter._getEvents (line 24)
- IF in IntroPresenter.__update (line 27)

## Name references

- dependency in IntroPresenter (line 13)
- IHolidayOpsController in IntroPresenter (line 13)
- dependency in IntroPresenter (line 14)
- IWinbackController in IntroPresenter (line 14)
- super in IntroPresenter.__init__ (line 17)
- IntroPresenter in IntroPresenter.__init__ (line 17)
- self in IntroPresenter.__init__ (line 17)
- ViewModel in IntroPresenter.__init__ (line 17)
- super in IntroPresenter._onLoading (line 20)
- IntroPresenter in IntroPresenter._onLoading (line 20)
- self in IntroPresenter._onLoading (line 20)
- args in IntroPresenter._onLoading (line 20)
- kwargs in IntroPresenter._onLoading (line 20)
- self in IntroPresenter._onLoading (line 21)
- self in IntroPresenter._getEvents (line 24)
- self in IntroPresenter._getEvents (line 24)
- self in IntroPresenter.__update (line 27)
- getHolidayOpsSetting in IntroPresenter.__update (line 27)
- HolidayOps in IntroPresenter.__update (line 27)
- self in IntroPresenter.__update (line 27)
- showHOResourcesIntro in IntroPresenter.__update (line 28)
- setHolidayOpsSetting in IntroPresenter.__update (line 29)
- HolidayOps in IntroPresenter.__update (line 29)
- True in IntroPresenter.__update (line 29)
