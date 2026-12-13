# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/main_content/kpi_item_model.py
- Source type: loose
- Package: 
- SHA-1: 94f49df59d84d8ff7bc6e101de50fc96807018df
- Status: **SOURCE_PARSED**
- Module: kpi_item_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- KpiItemModel — class (line 4)
  - Bases: ViewModel
- KpiItemModel.__slots__ — assignment (line 5)
- KpiItemModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=0)
- KpiItemModel.getName — method (line 10)
  - Arguments: self
- KpiItemModel.setName — method (line 13)
  - Arguments: self; value
- KpiItemModel.getValue — method (line 16)
  - Arguments: self
- KpiItemModel.setValue — method (line 19)
  - Arguments: self; value
- KpiItemModel._initialize — method (line 22)
  - Arguments: self

## Imports and inheritance

- kpi_item_model -> frameworks.wulf (IMPORTS, line 2)
- kpi_item_model.KpiItemModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- KpiItemModel.__init__ -> super().__init__ (line 8)
- KpiItemModel.__init__ -> super (line 8)
- KpiItemModel.getName -> self._getString (line 11)
- KpiItemModel.setName -> self._setString (line 14)
- KpiItemModel.getValue -> self._getString (line 17)
- KpiItemModel.setValue -> self._setString (line 20)
- KpiItemModel._initialize -> super()._initialize (line 23)
- KpiItemModel._initialize -> super (line 23)
- KpiItemModel._initialize -> self._addStringProperty (line 24)
- KpiItemModel._initialize -> self._addStringProperty (line 25)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getString [LOAD] (line 11)
- self._setString [LOAD] (line 14)
- self._getString [LOAD] (line 17)
- self._setString [LOAD] (line 20)
- super()._initialize [LOAD] (line 23)
- self._addStringProperty [LOAD] (line 24)
- self._addStringProperty [LOAD] (line 25)

## Control flow and exception handling

- RETURN in KpiItemModel.getName (line 11)
- RETURN in KpiItemModel.getValue (line 17)

## Name references

- super in KpiItemModel.__init__ (line 8)
- KpiItemModel in KpiItemModel.__init__ (line 8)
- self in KpiItemModel.__init__ (line 8)
- properties in KpiItemModel.__init__ (line 8)
- commands in KpiItemModel.__init__ (line 8)
- self in KpiItemModel.getName (line 11)
- self in KpiItemModel.setName (line 14)
- value in KpiItemModel.setName (line 14)
- self in KpiItemModel.getValue (line 17)
- self in KpiItemModel.setValue (line 20)
- value in KpiItemModel.setValue (line 20)
- super in KpiItemModel._initialize (line 23)
- KpiItemModel in KpiItemModel._initialize (line 23)
- self in KpiItemModel._initialize (line 23)
- self in KpiItemModel._initialize (line 24)
- self in KpiItemModel._initialize (line 25)
