# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/simple_text_view_model.py
- Source type: loose
- Package: 
- SHA-1: f9e769b58d1fa7ce6898110188120734e7dd200d
- Status: **SOURCE_PARSED**
- Module: simple_text_view_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- SimpleTextViewModel — class (line 5)
  - Bases: ViewModel
- SimpleTextViewModel.__slots__ — assignment (line 6)
- SimpleTextViewModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=0)
- SimpleTextViewModel.getText — method (line 11)
  - Arguments: self
- SimpleTextViewModel.setText — method (line 14)
  - Arguments: self; value
- SimpleTextViewModel.getImageSubstitutions — method (line 17)
  - Arguments: self
- SimpleTextViewModel.setImageSubstitutions — method (line 20)
  - Arguments: self; value
- SimpleTextViewModel.getImageSubstitutionsType — staticmethod (line 23)
  - Decorators: Name(id='staticmethod', ctx=Load())
- SimpleTextViewModel._initialize — method (line 27)
  - Arguments: self

## Imports and inheritance

- simple_text_view_model -> frameworks.wulf (IMPORTS, line 2)
- simple_text_view_model -> gui.impl.gen.view_models.views.dialogs.sub_views.image_substitution_view_model (IMPORTS, line 3)
- simple_text_view_model.SimpleTextViewModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- SimpleTextViewModel.__init__ -> super().__init__ (line 9)
- SimpleTextViewModel.__init__ -> super (line 9)
- SimpleTextViewModel.getText -> self._getString (line 12)
- SimpleTextViewModel.setText -> self._setString (line 15)
- SimpleTextViewModel.getImageSubstitutions -> self._getArray (line 18)
- SimpleTextViewModel.setImageSubstitutions -> self._setArray (line 21)
- SimpleTextViewModel._initialize -> super()._initialize (line 28)
- SimpleTextViewModel._initialize -> super (line 28)
- SimpleTextViewModel._initialize -> self._addStringProperty (line 29)
- SimpleTextViewModel._initialize -> self._addArrayProperty (line 30)
- SimpleTextViewModel._initialize -> Array (line 30)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getString [LOAD] (line 12)
- self._setString [LOAD] (line 15)
- self._getArray [LOAD] (line 18)
- self._setArray [LOAD] (line 21)
- super()._initialize [LOAD] (line 28)
- self._addStringProperty [LOAD] (line 29)
- self._addArrayProperty [LOAD] (line 30)

## Control flow and exception handling

- RETURN in SimpleTextViewModel.getText (line 12)
- RETURN in SimpleTextViewModel.getImageSubstitutions (line 18)
- RETURN in SimpleTextViewModel.getImageSubstitutionsType (line 25)

## Name references

- super in SimpleTextViewModel.__init__ (line 9)
- SimpleTextViewModel in SimpleTextViewModel.__init__ (line 9)
- self in SimpleTextViewModel.__init__ (line 9)
- properties in SimpleTextViewModel.__init__ (line 9)
- commands in SimpleTextViewModel.__init__ (line 9)
- self in SimpleTextViewModel.getText (line 12)
- self in SimpleTextViewModel.setText (line 15)
- value in SimpleTextViewModel.setText (line 15)
- self in SimpleTextViewModel.getImageSubstitutions (line 18)
- self in SimpleTextViewModel.setImageSubstitutions (line 21)
- value in SimpleTextViewModel.setImageSubstitutions (line 21)
- ImageSubstitutionViewModel in SimpleTextViewModel.getImageSubstitutionsType (line 25)
- super in SimpleTextViewModel._initialize (line 28)
- SimpleTextViewModel in SimpleTextViewModel._initialize (line 28)
- self in SimpleTextViewModel._initialize (line 28)
- self in SimpleTextViewModel._initialize (line 29)
- self in SimpleTextViewModel._initialize (line 30)
- Array in SimpleTextViewModel._initialize (line 30)
