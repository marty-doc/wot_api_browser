# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/lobby/lootbox_system/main_view.pyc
- Source type: loose
- Package: 
- SHA-1: 432c4476534a5fb34bee04761612cb7db35483b7
- Status: **BYTECODE_DECOMPILED**
- Module: main_view

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- MainViewPresenters — class (line 7)
  - Bases: BaseMainViewPresenters
- MainViewPresenters._loadHome — method (line 9)
  - Arguments: self
- MainViewPresenters._loadSingleBoxRewards — method (line 13)
  - Arguments: self
- MainViewPresenters._loadMultipleBoxesRewards — method (line 17)
  - Arguments: self
- MainView — class (line 22)
  - Bases: BaseMainView
- MainView._getPresentersMap — method (line 24)
  - Arguments: self
- MainWindow — class (line 28)
  - Bases: WindowImpl
- MainWindow.__init__ — method (line 30)
  - Arguments: self; layer; ctx
  - Defaults: Name(id='None', ctx=Load())

## Imports and inheritance

- main_view -> __future__ (IMPORTS, line 2)
- main_view -> frameworks.wulf (IMPORTS, line 3)
- main_view -> gui.impl.lobby.lootbox_system.base.main_view (IMPORTS, line 4)
- main_view -> gui.impl.pub (IMPORTS, line 5)
- main_view.MainViewPresenters -> BaseMainViewPresenters (INHERITS, line 7)
- main_view -> holiday_ops.gui.impl.lobby.lootbox_system.submodels.home (IMPORTS, line 10)
- main_view -> holiday_ops.gui.impl.lobby.lootbox_system.submodels.single_box_rewards (IMPORTS, line 14)
- main_view -> holiday_ops.gui.impl.lobby.lootbox_system.submodels.multiple_boxes_rewards (IMPORTS, line 18)
- main_view.MainView -> BaseMainView (INHERITS, line 22)
- main_view.MainWindow -> WindowImpl (INHERITS, line 28)

## Function and method calls

- MainViewPresenters._loadHome -> Home (line 11)
- MainViewPresenters._loadSingleBoxRewards -> SingleBoxRewards (line 15)
- MainViewPresenters._loadMultipleBoxesRewards -> MultipleBoxesRewards (line 19)
- MainView._getPresentersMap -> MainViewPresenters (line 25)
- MainWindow.__init__ -> super().__init__ (line 31)
- MainWindow.__init__ -> super (line 31)
- MainWindow.__init__ -> MainView (line 31)

## Attribute access

- self._mainView.viewModel.home [LOAD] (line 11)
- self._mainView.viewModel [LOAD] (line 11)
- self._mainView [LOAD] (line 11)
- self._mainView [LOAD] (line 11)
- self._mainView.viewModel.singleBoxRewards [LOAD] (line 15)
- self._mainView.viewModel [LOAD] (line 15)
- self._mainView [LOAD] (line 15)
- self._mainView [LOAD] (line 15)
- self._mainView.viewModel.multipleBoxesRewards [LOAD] (line 19)
- self._mainView.viewModel [LOAD] (line 19)
- self._mainView [LOAD] (line 19)
- self._mainView [LOAD] (line 19)
- super().__init__ [LOAD] (line 31)
- WindowFlags.WINDOW [LOAD] (line 31)
- WindowFlags.WINDOW_FULLSCREEN [LOAD] (line 31)

## Control flow and exception handling

- RETURN in MainViewPresenters._loadHome (line 11)
- RETURN in MainViewPresenters._loadSingleBoxRewards (line 15)
- RETURN in MainViewPresenters._loadMultipleBoxesRewards (line 19)
- RETURN in MainView._getPresentersMap (line 25)

## Name references

- Home in MainViewPresenters._loadHome (line 11)
- self in MainViewPresenters._loadHome (line 11)
- self in MainViewPresenters._loadHome (line 11)
- SingleBoxRewards in MainViewPresenters._loadSingleBoxRewards (line 15)
- self in MainViewPresenters._loadSingleBoxRewards (line 15)
- self in MainViewPresenters._loadSingleBoxRewards (line 15)
- MultipleBoxesRewards in MainViewPresenters._loadMultipleBoxesRewards (line 19)
- self in MainViewPresenters._loadMultipleBoxesRewards (line 19)
- self in MainViewPresenters._loadMultipleBoxesRewards (line 19)
- MainViewPresenters in MainView._getPresentersMap (line 25)
- self in MainView._getPresentersMap (line 25)
- super in MainWindow.__init__ (line 31)
- MainWindow in MainWindow.__init__ (line 31)
- self in MainWindow.__init__ (line 31)
- WindowFlags in MainWindow.__init__ (line 31)
- WindowFlags in MainWindow.__init__ (line 31)
- MainView in MainWindow.__init__ (line 31)
- ctx in MainWindow.__init__ (line 31)
- args in MainWindow.__init__ (line 31)
- kwargs in MainWindow.__init__ (line 31)
- layer in MainWindow.__init__ (line 31)
