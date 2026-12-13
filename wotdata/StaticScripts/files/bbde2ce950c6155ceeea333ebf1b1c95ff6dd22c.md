# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_map_view_model.py
- Source type: loose
- Package: 
- SHA-1: a375d21459cd3fc30b61c53c2961ec41776ba428
- Status: **SOURCE_PARSED**
- Module: select_map_view_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- SelectMapViewModel — class (line 4)
  - Bases: SelectOptionBaseItemViewModel
- SelectMapViewModel.__slots__ — assignment (line 5)
- SelectMapViewModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=5); Num(n=0)
- SelectMapViewModel.getText — method (line 10)
  - Arguments: self
- SelectMapViewModel.setText — method (line 13)
  - Arguments: self; value
- SelectMapViewModel._initialize — method (line 16)
  - Arguments: self

## Imports and inheritance

- select_map_view_model -> gui.impl.gen.view_models.views.dialogs.sub_views.select_option_base_item_view_model (IMPORTS, line 2)
- select_map_view_model.SelectMapViewModel -> SelectOptionBaseItemViewModel (INHERITS, line 4)

## Function and method calls

- SelectMapViewModel.__init__ -> super().__init__ (line 8)
- SelectMapViewModel.__init__ -> super (line 8)
- SelectMapViewModel.getText -> self._getString (line 11)
- SelectMapViewModel.setText -> self._setString (line 14)
- SelectMapViewModel._initialize -> super()._initialize (line 17)
- SelectMapViewModel._initialize -> super (line 17)
- SelectMapViewModel._initialize -> self._addStringProperty (line 18)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getString [LOAD] (line 11)
- self._setString [LOAD] (line 14)
- super()._initialize [LOAD] (line 17)
- self._addStringProperty [LOAD] (line 18)

## Control flow and exception handling

- RETURN in SelectMapViewModel.getText (line 11)

## Name references

- super in SelectMapViewModel.__init__ (line 8)
- SelectMapViewModel in SelectMapViewModel.__init__ (line 8)
- self in SelectMapViewModel.__init__ (line 8)
- properties in SelectMapViewModel.__init__ (line 8)
- commands in SelectMapViewModel.__init__ (line 8)
- self in SelectMapViewModel.getText (line 11)
- self in SelectMapViewModel.setText (line 14)
- value in SelectMapViewModel.setText (line 14)
- super in SelectMapViewModel._initialize (line 17)
- SelectMapViewModel in SelectMapViewModel._initialize (line 17)
- self in SelectMapViewModel._initialize (line 17)
- self in SelectMapViewModel._initialize (line 18)
