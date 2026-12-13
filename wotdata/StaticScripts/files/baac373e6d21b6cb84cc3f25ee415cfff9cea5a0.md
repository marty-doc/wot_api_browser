# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_card_types.py
- Source type: loose
- Package: 
- SHA-1: 1d63e48158c80557b5f09d3e0d8d7cc7321918fa
- Status: **SOURCE_PARSED**
- Module: mode_selector_card_types

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ModeSelectorCardTypes — class (line 4)
  - Bases: ViewModel
- ModeSelectorCardTypes.__slots__ — assignment (line 5)
- ModeSelectorCardTypes.DEFAULT — assignment (line 6)
- ModeSelectorCardTypes.RANDOM — assignment (line 7)
- ModeSelectorCardTypes.RANKED — assignment (line 8)
- ModeSelectorCardTypes.MAPBOX — assignment (line 9)
- ModeSelectorCardTypes.EPIC_BATTLE — assignment (line 10)
- ModeSelectorCardTypes.BATTLE_ROYALE — assignment (line 11)
- ModeSelectorCardTypes.FUN_RANDOM — assignment (line 12)
- ModeSelectorCardTypes.__init__ — method (line 14)
  - Arguments: self; properties; commands
  - Defaults: Num(n=0); Num(n=0)
- ModeSelectorCardTypes._initialize — method (line 17)
  - Arguments: self

## Imports and inheritance

- mode_selector_card_types -> frameworks.wulf (IMPORTS, line 2)
- mode_selector_card_types.ModeSelectorCardTypes -> ViewModel (INHERITS, line 4)

## Function and method calls

- ModeSelectorCardTypes.__init__ -> super().__init__ (line 15)
- ModeSelectorCardTypes.__init__ -> super (line 15)
- ModeSelectorCardTypes._initialize -> super()._initialize (line 18)
- ModeSelectorCardTypes._initialize -> super (line 18)

## Attribute access

- super().__init__ [LOAD] (line 15)
- super()._initialize [LOAD] (line 18)

## Control flow and exception handling


## Name references

- super in ModeSelectorCardTypes.__init__ (line 15)
- ModeSelectorCardTypes in ModeSelectorCardTypes.__init__ (line 15)
- self in ModeSelectorCardTypes.__init__ (line 15)
- properties in ModeSelectorCardTypes.__init__ (line 15)
- commands in ModeSelectorCardTypes.__init__ (line 15)
- super in ModeSelectorCardTypes._initialize (line 18)
- ModeSelectorCardTypes in ModeSelectorCardTypes._initialize (line 18)
- self in ModeSelectorCardTypes._initialize (line 18)
