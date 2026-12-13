# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/common/region_model.py
- Source type: loose
- Package: 
- SHA-1: 4ebbd2df4ec8bda102d79af7bf38049f8a5c4969
- Status: **SOURCE_PARSED**
- Module: region_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- RegionModel — class (line 4)
  - Bases: ViewModel
- RegionModel.__slots__ — assignment (line 5)
- RegionModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=0)
- RegionModel.getRealm — method (line 10)
  - Arguments: self
- RegionModel.setRealm — method (line 13)
  - Arguments: self; value
- RegionModel.getLanguage — method (line 16)
  - Arguments: self
- RegionModel.setLanguage — method (line 19)
  - Arguments: self; value
- RegionModel._initialize — method (line 22)
  - Arguments: self

## Imports and inheritance

- region_model -> frameworks.wulf (IMPORTS, line 2)
- region_model.RegionModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- RegionModel.__init__ -> super().__init__ (line 8)
- RegionModel.__init__ -> super (line 8)
- RegionModel.getRealm -> self._getString (line 11)
- RegionModel.setRealm -> self._setString (line 14)
- RegionModel.getLanguage -> self._getString (line 17)
- RegionModel.setLanguage -> self._setString (line 20)
- RegionModel._initialize -> super()._initialize (line 23)
- RegionModel._initialize -> super (line 23)
- RegionModel._initialize -> self._addStringProperty (line 24)
- RegionModel._initialize -> self._addStringProperty (line 25)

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

- RETURN in RegionModel.getRealm (line 11)
- RETURN in RegionModel.getLanguage (line 17)

## Name references

- super in RegionModel.__init__ (line 8)
- RegionModel in RegionModel.__init__ (line 8)
- self in RegionModel.__init__ (line 8)
- properties in RegionModel.__init__ (line 8)
- commands in RegionModel.__init__ (line 8)
- self in RegionModel.getRealm (line 11)
- self in RegionModel.setRealm (line 14)
- value in RegionModel.setRealm (line 14)
- self in RegionModel.getLanguage (line 17)
- self in RegionModel.setLanguage (line 20)
- value in RegionModel.setLanguage (line 20)
- super in RegionModel._initialize (line 23)
- RegionModel in RegionModel._initialize (line 23)
- self in RegionModel._initialize (line 23)
- self in RegionModel._initialize (line 24)
- self in RegionModel._initialize (line 25)
