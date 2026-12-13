# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/battle/pve_base/progress_counter/state_machine/machine.py
- Source type: loose
- Package: 
- SHA-1: 3ba3fd04cba5f2ca33a794351678f6e8633e811d
- Status: **SOURCE_PARSED**
- Module: machine

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ProgressCounterStateMachine — class (line 7)
  - Bases: BaseStateMachine
- ProgressCounterStateMachine.configure — method (line 9)
  - Arguments: self; view; widgetType; widgetId
- ProgressCounterStateMachine.configure.initialState — assignment (line 10)
- ProgressCounterStateMachine.configure.appearanceState — assignment (line 11)
- ProgressCounterStateMachine.configure.regularState — assignment (line 12)
- ProgressCounterStateMachine.configure.hiddenState — assignment (line 13)

## Imports and inheritance

- machine -> __future__ (IMPORTS, line 2)
- machine -> gui.Scaleform.daapi.view.battle.pve_base.base.state_machine.machine (IMPORTS, line 3)
- machine -> gui.Scaleform.daapi.view.battle.pve_base.progress_counter.state_machine (IMPORTS, line 4)
- machine -> gui.Scaleform.daapi.view.battle.pve_base.progress_counter.state_machine (IMPORTS, line 5)
- machine.ProgressCounterStateMachine -> BaseStateMachine (INHERITS, line 7)

## Function and method calls

- ProgressCounterStateMachine.configure -> states.InitialState (line 10)
- ProgressCounterStateMachine.configure -> states.AppearanceState (line 11)
- ProgressCounterStateMachine.configure -> states.RegularState (line 12)
- ProgressCounterStateMachine.configure -> states.HiddenState (line 13)
- ProgressCounterStateMachine.configure -> initialState.configure (line 14)
- ProgressCounterStateMachine.configure -> appearanceState.configure (line 15)
- ProgressCounterStateMachine.configure -> regularState.configure (line 16)
- ProgressCounterStateMachine.configure -> hiddenState.configure (line 17)
- ProgressCounterStateMachine.configure -> initialState.addTransition (line 18)
- ProgressCounterStateMachine.configure -> transitions.ToAppearanceTransition (line 18)
- ProgressCounterStateMachine.configure -> initialState.addTransition (line 19)
- ProgressCounterStateMachine.configure -> transitions.ToRegularTransition (line 19)
- ProgressCounterStateMachine.configure -> appearanceState.addTransition (line 20)
- ProgressCounterStateMachine.configure -> transitions.ToRegularTransition (line 20)
- ProgressCounterStateMachine.configure -> appearanceState.addTransition (line 21)
- ProgressCounterStateMachine.configure -> transitions.ToHiddenTransition (line 21)
- ProgressCounterStateMachine.configure -> regularState.addTransition (line 22)
- ProgressCounterStateMachine.configure -> transitions.ToHiddenTransition (line 22)
- ProgressCounterStateMachine.configure -> self.addState (line 23)
- ProgressCounterStateMachine.configure -> self.addState (line 24)
- ProgressCounterStateMachine.configure -> self.addState (line 25)
- ProgressCounterStateMachine.configure -> self.addState (line 26)

## Attribute access

- states.InitialState [LOAD] (line 10)
- states.AppearanceState [LOAD] (line 11)
- states.RegularState [LOAD] (line 12)
- states.HiddenState [LOAD] (line 13)
- initialState.configure [LOAD] (line 14)
- appearanceState.configure [LOAD] (line 15)
- regularState.configure [LOAD] (line 16)
- hiddenState.configure [LOAD] (line 17)
- initialState.addTransition [LOAD] (line 18)
- transitions.ToAppearanceTransition [LOAD] (line 18)
- initialState.addTransition [LOAD] (line 19)
- transitions.ToRegularTransition [LOAD] (line 19)
- appearanceState.addTransition [LOAD] (line 20)
- transitions.ToRegularTransition [LOAD] (line 20)
- appearanceState.addTransition [LOAD] (line 21)
- transitions.ToHiddenTransition [LOAD] (line 21)
- regularState.addTransition [LOAD] (line 22)
- transitions.ToHiddenTransition [LOAD] (line 22)
- self.addState [LOAD] (line 23)
- self.addState [LOAD] (line 24)
- self.addState [LOAD] (line 25)
- self.addState [LOAD] (line 26)

## Control flow and exception handling


## Name references

- states in ProgressCounterStateMachine.configure (line 10)
- states in ProgressCounterStateMachine.configure (line 11)
- states in ProgressCounterStateMachine.configure (line 12)
- states in ProgressCounterStateMachine.configure (line 13)
- initialState in ProgressCounterStateMachine.configure (line 14)
- view in ProgressCounterStateMachine.configure (line 14)
- widgetType in ProgressCounterStateMachine.configure (line 14)
- widgetId in ProgressCounterStateMachine.configure (line 14)
- appearanceState in ProgressCounterStateMachine.configure (line 15)
- view in ProgressCounterStateMachine.configure (line 15)
- widgetType in ProgressCounterStateMachine.configure (line 15)
- widgetId in ProgressCounterStateMachine.configure (line 15)
- regularState in ProgressCounterStateMachine.configure (line 16)
- view in ProgressCounterStateMachine.configure (line 16)
- widgetType in ProgressCounterStateMachine.configure (line 16)
- widgetId in ProgressCounterStateMachine.configure (line 16)
- hiddenState in ProgressCounterStateMachine.configure (line 17)
- view in ProgressCounterStateMachine.configure (line 17)
- widgetType in ProgressCounterStateMachine.configure (line 17)
- widgetId in ProgressCounterStateMachine.configure (line 17)
- initialState in ProgressCounterStateMachine.configure (line 18)
- transitions in ProgressCounterStateMachine.configure (line 18)
- appearanceState in ProgressCounterStateMachine.configure (line 18)
- initialState in ProgressCounterStateMachine.configure (line 19)
- transitions in ProgressCounterStateMachine.configure (line 19)
- regularState in ProgressCounterStateMachine.configure (line 19)
- appearanceState in ProgressCounterStateMachine.configure (line 20)
- transitions in ProgressCounterStateMachine.configure (line 20)
- regularState in ProgressCounterStateMachine.configure (line 20)
- appearanceState in ProgressCounterStateMachine.configure (line 21)
- transitions in ProgressCounterStateMachine.configure (line 21)
- hiddenState in ProgressCounterStateMachine.configure (line 21)
- regularState in ProgressCounterStateMachine.configure (line 22)
- transitions in ProgressCounterStateMachine.configure (line 22)
- hiddenState in ProgressCounterStateMachine.configure (line 22)
- self in ProgressCounterStateMachine.configure (line 23)
- initialState in ProgressCounterStateMachine.configure (line 23)
- self in ProgressCounterStateMachine.configure (line 24)
- appearanceState in ProgressCounterStateMachine.configure (line 24)
- self in ProgressCounterStateMachine.configure (line 25)
- regularState in ProgressCounterStateMachine.configure (line 25)
- self in ProgressCounterStateMachine.configure (line 26)
- hiddenState in ProgressCounterStateMachine.configure (line 26)
