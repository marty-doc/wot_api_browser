# Static script analysis

- Source: scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/parallax_view_model.py
- Source type: loose
- Package: 
- SHA-1: d23d3922200cba505e81ecf27d1d4ccc69e94956
- Status: **SOURCE_PARSED**
- Module: parallax_view_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ParallaxViewModel — class (line 5)
  - Bases: ViewModel
- ParallaxViewModel.__slots__ — assignment (line 6)
- ParallaxViewModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=1)
- ParallaxViewModel.parallax — property (line 11)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ParallaxViewModel.getParallaxType — staticmethod (line 15)
  - Decorators: Name(id='staticmethod', ctx=Load())
- ParallaxViewModel.getIsParallaxEnabled — method (line 19)
  - Arguments: self
- ParallaxViewModel.setIsParallaxEnabled — method (line 22)
  - Arguments: self; value
- ParallaxViewModel._initialize — method (line 25)
  - Arguments: self

## Imports and inheritance

- parallax_view_model -> frameworks.wulf (IMPORTS, line 2)
- parallax_view_model -> last_stand.gui.impl.gen.view_models.views.lobby.widgets.parallax_model (IMPORTS, line 3)
- parallax_view_model.ParallaxViewModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- ParallaxViewModel.__init__ -> super().__init__ (line 9)
- ParallaxViewModel.__init__ -> super (line 9)
- ParallaxViewModel.parallax -> self._getViewModel (line 13)
- ParallaxViewModel.getIsParallaxEnabled -> self._getBool (line 20)
- ParallaxViewModel.setIsParallaxEnabled -> self._setBool (line 23)
- ParallaxViewModel._initialize -> super()._initialize (line 26)
- ParallaxViewModel._initialize -> super (line 26)
- ParallaxViewModel._initialize -> self._addViewModelProperty (line 27)
- ParallaxViewModel._initialize -> ParallaxModel (line 27)
- ParallaxViewModel._initialize -> self._addBoolProperty (line 28)
- ParallaxViewModel._initialize -> self._addCommand (line 29)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getViewModel [LOAD] (line 13)
- self._getBool [LOAD] (line 20)
- self._setBool [LOAD] (line 23)
- super()._initialize [LOAD] (line 26)
- self._addViewModelProperty [LOAD] (line 27)
- self._addBoolProperty [LOAD] (line 28)
- self.onSlide [STORE] (line 29)
- self._addCommand [LOAD] (line 29)

## Control flow and exception handling

- RETURN in ParallaxViewModel.parallax (line 13)
- RETURN in ParallaxViewModel.getParallaxType (line 17)
- RETURN in ParallaxViewModel.getIsParallaxEnabled (line 20)
- ATTRIBUTE_ASSIGNMENT in ParallaxViewModel._initialize (line 29)

## Name references

- super in ParallaxViewModel.__init__ (line 9)
- ParallaxViewModel in ParallaxViewModel.__init__ (line 9)
- self in ParallaxViewModel.__init__ (line 9)
- properties in ParallaxViewModel.__init__ (line 9)
- commands in ParallaxViewModel.__init__ (line 9)
- self in ParallaxViewModel.parallax (line 13)
- ParallaxModel in ParallaxViewModel.getParallaxType (line 17)
- self in ParallaxViewModel.getIsParallaxEnabled (line 20)
- self in ParallaxViewModel.setIsParallaxEnabled (line 23)
- value in ParallaxViewModel.setIsParallaxEnabled (line 23)
- super in ParallaxViewModel._initialize (line 26)
- ParallaxViewModel in ParallaxViewModel._initialize (line 26)
- self in ParallaxViewModel._initialize (line 26)
- self in ParallaxViewModel._initialize (line 27)
- ParallaxModel in ParallaxViewModel._initialize (line 27)
- self in ParallaxViewModel._initialize (line 28)
- False in ParallaxViewModel._initialize (line 28)
- self in ParallaxViewModel._initialize (line 29)
- self in ParallaxViewModel._initialize (line 29)
