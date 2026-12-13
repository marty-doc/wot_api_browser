# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/dog_tags_model.py
- Source type: loose
- Package: 
- SHA-1: 3c5f9511ebb0e62826f3daed3ace5c28d4b9ae53
- Status: **SOURCE_PARSED**
- Module: dog_tags_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- DogTagsModel — class (line 5)
  - Bases: ViewModel
- DogTagsModel.__slots__ — assignment (line 6)
- DogTagsModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=3); Num(n=0)
- DogTagsModel.customizableDogTag — property (line 11)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- DogTagsModel.getCustomizableDogTagType — staticmethod (line 15)
  - Decorators: Name(id='staticmethod', ctx=Load())
- DogTagsModel.animatedDogTag — property (line 19)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- DogTagsModel.getAnimatedDogTagType — staticmethod (line 23)
  - Decorators: Name(id='staticmethod', ctx=Load())
- DogTagsModel.getIsEnabled — method (line 27)
  - Arguments: self
- DogTagsModel.setIsEnabled — method (line 30)
  - Arguments: self; value
- DogTagsModel._initialize — method (line 33)
  - Arguments: self

## Imports and inheritance

- dog_tags_model -> frameworks.wulf (IMPORTS, line 2)
- dog_tags_model -> gui.impl.gen.view_models.views.lobby.account_dashboard.dog_tag_model (IMPORTS, line 3)
- dog_tags_model.DogTagsModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- DogTagsModel.__init__ -> super().__init__ (line 9)
- DogTagsModel.__init__ -> super (line 9)
- DogTagsModel.customizableDogTag -> self._getViewModel (line 13)
- DogTagsModel.animatedDogTag -> self._getViewModel (line 21)
- DogTagsModel.getIsEnabled -> self._getBool (line 28)
- DogTagsModel.setIsEnabled -> self._setBool (line 31)
- DogTagsModel._initialize -> super()._initialize (line 34)
- DogTagsModel._initialize -> super (line 34)
- DogTagsModel._initialize -> self._addViewModelProperty (line 35)
- DogTagsModel._initialize -> DogTagModel (line 35)
- DogTagsModel._initialize -> self._addViewModelProperty (line 36)
- DogTagsModel._initialize -> DogTagModel (line 36)
- DogTagsModel._initialize -> self._addBoolProperty (line 37)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getViewModel [LOAD] (line 13)
- self._getViewModel [LOAD] (line 21)
- self._getBool [LOAD] (line 28)
- self._setBool [LOAD] (line 31)
- super()._initialize [LOAD] (line 34)
- self._addViewModelProperty [LOAD] (line 35)
- self._addViewModelProperty [LOAD] (line 36)
- self._addBoolProperty [LOAD] (line 37)

## Control flow and exception handling

- RETURN in DogTagsModel.customizableDogTag (line 13)
- RETURN in DogTagsModel.getCustomizableDogTagType (line 17)
- RETURN in DogTagsModel.animatedDogTag (line 21)
- RETURN in DogTagsModel.getAnimatedDogTagType (line 25)
- RETURN in DogTagsModel.getIsEnabled (line 28)

## Name references

- super in DogTagsModel.__init__ (line 9)
- DogTagsModel in DogTagsModel.__init__ (line 9)
- self in DogTagsModel.__init__ (line 9)
- properties in DogTagsModel.__init__ (line 9)
- commands in DogTagsModel.__init__ (line 9)
- self in DogTagsModel.customizableDogTag (line 13)
- DogTagModel in DogTagsModel.getCustomizableDogTagType (line 17)
- self in DogTagsModel.animatedDogTag (line 21)
- DogTagModel in DogTagsModel.getAnimatedDogTagType (line 25)
- self in DogTagsModel.getIsEnabled (line 28)
- self in DogTagsModel.setIsEnabled (line 31)
- value in DogTagsModel.setIsEnabled (line 31)
- super in DogTagsModel._initialize (line 34)
- DogTagsModel in DogTagsModel._initialize (line 34)
- self in DogTagsModel._initialize (line 34)
- self in DogTagsModel._initialize (line 35)
- DogTagModel in DogTagsModel._initialize (line 35)
- self in DogTagsModel._initialize (line 36)
- DogTagModel in DogTagsModel._initialize (line 36)
- self in DogTagsModel._initialize (line 37)
- True in DogTagsModel._initialize (line 37)
