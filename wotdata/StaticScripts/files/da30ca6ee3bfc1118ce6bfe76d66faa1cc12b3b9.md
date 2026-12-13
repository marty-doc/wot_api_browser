# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/game_mode_rows_model.py
- Source type: loose
- Package: 
- SHA-1: 2480f5ea302a7ab7bf24cca9558ce647c2a6f2ac
- Status: **SOURCE_PARSED**
- Module: game_mode_rows_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- GameModeRowsModel — class (line 5)
  - Bases: ViewModel
- GameModeRowsModel.__slots__ — assignment (line 6)
- GameModeRowsModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=1); Num(n=0)
- GameModeRowsModel.getCell — method (line 11)
  - Arguments: self
- GameModeRowsModel.setCell — method (line 14)
  - Arguments: self; value
- GameModeRowsModel.getCellType — staticmethod (line 17)
  - Decorators: Name(id='staticmethod', ctx=Load())
- GameModeRowsModel._initialize — method (line 21)
  - Arguments: self

## Imports and inheritance

- game_mode_rows_model -> frameworks.wulf (IMPORTS, line 2)
- game_mode_rows_model -> gui.impl.gen.view_models.views.lobby.battle_pass.game_mode_cell_model (IMPORTS, line 3)
- game_mode_rows_model.GameModeRowsModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- GameModeRowsModel.__init__ -> super().__init__ (line 9)
- GameModeRowsModel.__init__ -> super (line 9)
- GameModeRowsModel.getCell -> self._getArray (line 12)
- GameModeRowsModel.setCell -> self._setArray (line 15)
- GameModeRowsModel._initialize -> super()._initialize (line 22)
- GameModeRowsModel._initialize -> super (line 22)
- GameModeRowsModel._initialize -> self._addArrayProperty (line 23)
- GameModeRowsModel._initialize -> Array (line 23)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getArray [LOAD] (line 12)
- self._setArray [LOAD] (line 15)
- super()._initialize [LOAD] (line 22)
- self._addArrayProperty [LOAD] (line 23)

## Control flow and exception handling

- RETURN in GameModeRowsModel.getCell (line 12)
- RETURN in GameModeRowsModel.getCellType (line 19)

## Name references

- super in GameModeRowsModel.__init__ (line 9)
- GameModeRowsModel in GameModeRowsModel.__init__ (line 9)
- self in GameModeRowsModel.__init__ (line 9)
- properties in GameModeRowsModel.__init__ (line 9)
- commands in GameModeRowsModel.__init__ (line 9)
- self in GameModeRowsModel.getCell (line 12)
- self in GameModeRowsModel.setCell (line 15)
- value in GameModeRowsModel.setCell (line 15)
- GameModeCellModel in GameModeRowsModel.getCellType (line 19)
- super in GameModeRowsModel._initialize (line 22)
- GameModeRowsModel in GameModeRowsModel._initialize (line 22)
- self in GameModeRowsModel._initialize (line 22)
- self in GameModeRowsModel._initialize (line 23)
- Array in GameModeRowsModel._initialize (line 23)
