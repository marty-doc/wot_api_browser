# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/hangar/user_missions_widget_model.py
- Source type: loose
- Package: 
- SHA-1: c3b8eab74eb06be198217f342024258c138e2b32
- Status: **SOURCE_PARSED**
- Module: user_missions_widget_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- UserMissionsWidgetModel — class (line 6)
  - Bases: ViewModel
- UserMissionsWidgetModel.__slots__ — assignment (line 7)
- UserMissionsWidgetModel.__init__ — method (line 9)
  - Arguments: self; properties; commands
  - Defaults: Num(n=4); Num(n=1)
- UserMissionsWidgetModel.getSlides — method (line 12)
  - Arguments: self
- UserMissionsWidgetModel.setSlides — method (line 15)
  - Arguments: self; value
- UserMissionsWidgetModel.getSlidesType — staticmethod (line 18)
  - Decorators: Name(id='staticmethod', ctx=Load())
- UserMissionsWidgetModel.getSelectedSlide — method (line 22)
  - Arguments: self
- UserMissionsWidgetModel.setSelectedSlide — method (line 25)
  - Arguments: self; value
- UserMissionsWidgetModel.getPlugins — method (line 28)
  - Arguments: self
- UserMissionsWidgetModel.setPlugins — method (line 31)
  - Arguments: self; value
- UserMissionsWidgetModel.getPluginsType — staticmethod (line 34)
  - Decorators: Name(id='staticmethod', ctx=Load())
- UserMissionsWidgetModel.getVisibleGroups — method (line 38)
  - Arguments: self
- UserMissionsWidgetModel.setVisibleGroups — method (line 41)
  - Arguments: self; value
- UserMissionsWidgetModel.getVisibleGroupsType — staticmethod (line 44)
  - Decorators: Name(id='staticmethod', ctx=Load())
- UserMissionsWidgetModel._initialize — method (line 48)
  - Arguments: self

## Imports and inheritance

- user_missions_widget_model -> frameworks.wulf (IMPORTS, line 2)
- user_missions_widget_model -> gui.impl.gen.view_models.views.lobby.hangar.user_missions_plugin_model (IMPORTS, line 3)
- user_missions_widget_model -> gui.impl.gen.view_models.views.lobby.hangar.user_missions_slide_model (IMPORTS, line 4)
- user_missions_widget_model.UserMissionsWidgetModel -> ViewModel (INHERITS, line 6)

## Function and method calls

- UserMissionsWidgetModel.__init__ -> super().__init__ (line 10)
- UserMissionsWidgetModel.__init__ -> super (line 10)
- UserMissionsWidgetModel.getSlides -> self._getArray (line 13)
- UserMissionsWidgetModel.setSlides -> self._setArray (line 16)
- UserMissionsWidgetModel.getSelectedSlide -> self._getString (line 23)
- UserMissionsWidgetModel.setSelectedSlide -> self._setString (line 26)
- UserMissionsWidgetModel.getPlugins -> self._getMap (line 29)
- UserMissionsWidgetModel.setPlugins -> self._setMap (line 32)
- UserMissionsWidgetModel.getVisibleGroups -> self._getArray (line 39)
- UserMissionsWidgetModel.setVisibleGroups -> self._setArray (line 42)
- UserMissionsWidgetModel._initialize -> super()._initialize (line 49)
- UserMissionsWidgetModel._initialize -> super (line 49)
- UserMissionsWidgetModel._initialize -> self._addArrayProperty (line 50)
- UserMissionsWidgetModel._initialize -> Array (line 50)
- UserMissionsWidgetModel._initialize -> self._addStringProperty (line 51)
- UserMissionsWidgetModel._initialize -> self._addMapProperty (line 52)
- UserMissionsWidgetModel._initialize -> Map (line 52)
- UserMissionsWidgetModel._initialize -> self._addArrayProperty (line 53)
- UserMissionsWidgetModel._initialize -> Array (line 53)
- UserMissionsWidgetModel._initialize -> self._addCommand (line 54)

## Attribute access

- super().__init__ [LOAD] (line 10)
- self._getArray [LOAD] (line 13)
- self._setArray [LOAD] (line 16)
- self._getString [LOAD] (line 23)
- self._setString [LOAD] (line 26)
- self._getMap [LOAD] (line 29)
- self._setMap [LOAD] (line 32)
- self._getArray [LOAD] (line 39)
- self._setArray [LOAD] (line 42)
- super()._initialize [LOAD] (line 49)
- self._addArrayProperty [LOAD] (line 50)
- self._addStringProperty [LOAD] (line 51)
- self._addMapProperty [LOAD] (line 52)
- self._addArrayProperty [LOAD] (line 53)
- self.onSlideChanged [STORE] (line 54)
- self._addCommand [LOAD] (line 54)

## Control flow and exception handling

- RETURN in UserMissionsWidgetModel.getSlides (line 13)
- RETURN in UserMissionsWidgetModel.getSlidesType (line 20)
- RETURN in UserMissionsWidgetModel.getSelectedSlide (line 23)
- RETURN in UserMissionsWidgetModel.getPlugins (line 29)
- RETURN in UserMissionsWidgetModel.getPluginsType (line 36)
- RETURN in UserMissionsWidgetModel.getVisibleGroups (line 39)
- RETURN in UserMissionsWidgetModel.getVisibleGroupsType (line 46)
- ATTRIBUTE_ASSIGNMENT in UserMissionsWidgetModel._initialize (line 54)

## Name references

- super in UserMissionsWidgetModel.__init__ (line 10)
- UserMissionsWidgetModel in UserMissionsWidgetModel.__init__ (line 10)
- self in UserMissionsWidgetModel.__init__ (line 10)
- properties in UserMissionsWidgetModel.__init__ (line 10)
- commands in UserMissionsWidgetModel.__init__ (line 10)
- self in UserMissionsWidgetModel.getSlides (line 13)
- self in UserMissionsWidgetModel.setSlides (line 16)
- value in UserMissionsWidgetModel.setSlides (line 16)
- UserMissionsSlideModel in UserMissionsWidgetModel.getSlidesType (line 20)
- self in UserMissionsWidgetModel.getSelectedSlide (line 23)
- self in UserMissionsWidgetModel.setSelectedSlide (line 26)
- value in UserMissionsWidgetModel.setSelectedSlide (line 26)
- self in UserMissionsWidgetModel.getPlugins (line 29)
- self in UserMissionsWidgetModel.setPlugins (line 32)
- value in UserMissionsWidgetModel.setPlugins (line 32)
- int in UserMissionsWidgetModel.getPluginsType (line 36)
- UserMissionsPluginModel in UserMissionsWidgetModel.getPluginsType (line 36)
- self in UserMissionsWidgetModel.getVisibleGroups (line 39)
- self in UserMissionsWidgetModel.setVisibleGroups (line 42)
- value in UserMissionsWidgetModel.setVisibleGroups (line 42)
- unicode in UserMissionsWidgetModel.getVisibleGroupsType (line 46)
- super in UserMissionsWidgetModel._initialize (line 49)
- UserMissionsWidgetModel in UserMissionsWidgetModel._initialize (line 49)
- self in UserMissionsWidgetModel._initialize (line 49)
- self in UserMissionsWidgetModel._initialize (line 50)
- Array in UserMissionsWidgetModel._initialize (line 50)
- self in UserMissionsWidgetModel._initialize (line 51)
- self in UserMissionsWidgetModel._initialize (line 52)
- Map in UserMissionsWidgetModel._initialize (line 52)
- int in UserMissionsWidgetModel._initialize (line 52)
- UserMissionsPluginModel in UserMissionsWidgetModel._initialize (line 52)
- self in UserMissionsWidgetModel._initialize (line 53)
- Array in UserMissionsWidgetModel._initialize (line 53)
- self in UserMissionsWidgetModel._initialize (line 54)
- self in UserMissionsWidgetModel._initialize (line 54)
