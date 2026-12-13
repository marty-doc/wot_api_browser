# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_box_question_model.pyc
- Source type: loose
- Package: 
- SHA-1: 9b66f095f3593a44d33a360735d33a329a98bda1
- Status: **BYTECODE_DECOMPILED**
- Module: map_box_question_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- QuestionType — class (line 8)
  - Bases: Enum
- QuestionType.VEHICLE — assignment (line 9)
- QuestionType.IMAGE — assignment (line 10)
- QuestionType.TABLE — assignment (line 11)
- QuestionType.INTERACTIVE_MAP — assignment (line 12)
- QuestionType.TEXT — assignment (line 13)
- QuestionType.UNDEFINED — assignment (line 14)
- QuestionType.ALTERNATIVE — assignment (line 15)
- QuestionType.MULTIPLE_CHOICE — assignment (line 16)
- MapBoxQuestionModel — class (line 19)
  - Bases: ViewModel
- MapBoxQuestionModel.__slots__ — assignment (line 20)
- MapBoxQuestionModel.__init__ — method (line 22)
  - Arguments: self; properties; commands
  - Defaults: Num(n=8); Num(n=0)
- MapBoxQuestionModel.answers — property (line 25)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- MapBoxQuestionModel.getAnswersType — staticmethod (line 29)
  - Decorators: Name(id='staticmethod', ctx=Load())
- MapBoxQuestionModel.options — property (line 33)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- MapBoxQuestionModel.getOptionsType — staticmethod (line 37)
  - Decorators: Name(id='staticmethod', ctx=Load())
- MapBoxQuestionModel.getType — method (line 41)
  - Arguments: self
- MapBoxQuestionModel.setType — method (line 44)
  - Arguments: self; value
- MapBoxQuestionModel.getImagePath — method (line 47)
  - Arguments: self
- MapBoxQuestionModel.setImagePath — method (line 50)
  - Arguments: self; value
- MapBoxQuestionModel.getPathPrefix — method (line 53)
  - Arguments: self
- MapBoxQuestionModel.setPathPrefix — method (line 56)
  - Arguments: self; value
- MapBoxQuestionModel.getShowIcons — method (line 59)
  - Arguments: self
- MapBoxQuestionModel.setShowIcons — method (line 62)
  - Arguments: self; value
- MapBoxQuestionModel.getQuestionId — method (line 65)
  - Arguments: self
- MapBoxQuestionModel.setQuestionId — method (line 68)
  - Arguments: self; value
- MapBoxQuestionModel.getTitleParams — method (line 71)
  - Arguments: self
- MapBoxQuestionModel.setTitleParams — method (line 74)
  - Arguments: self; value
- MapBoxQuestionModel.getTitleParamsType — staticmethod (line 77)
  - Decorators: Name(id='staticmethod', ctx=Load())
- MapBoxQuestionModel._initialize — method (line 81)
  - Arguments: self

## Imports and inheritance

- map_box_question_model -> enum (IMPORTS, line 2)
- map_box_question_model -> frameworks.wulf (IMPORTS, line 3)
- map_box_question_model -> gui.impl.wrappers.user_list_model (IMPORTS, line 4)
- map_box_question_model -> gui.impl.gen.view_models.views.lobby.mapbox.map_box_answers_model (IMPORTS, line 5)
- map_box_question_model -> gui.impl.gen.view_models.views.lobby.mapbox.map_box_option_model (IMPORTS, line 6)
- map_box_question_model.QuestionType -> Enum (INHERITS, line 8)
- map_box_question_model.MapBoxQuestionModel -> ViewModel (INHERITS, line 19)

## Function and method calls

- MapBoxQuestionModel.__init__ -> super().__init__ (line 23)
- MapBoxQuestionModel.__init__ -> super (line 23)
- MapBoxQuestionModel.answers -> self._getViewModel (line 27)
- MapBoxQuestionModel.options -> self._getViewModel (line 35)
- MapBoxQuestionModel.getType -> QuestionType (line 42)
- MapBoxQuestionModel.getType -> self._getString (line 42)
- MapBoxQuestionModel.setType -> self._setString (line 45)
- MapBoxQuestionModel.getImagePath -> self._getString (line 48)
- MapBoxQuestionModel.setImagePath -> self._setString (line 51)
- MapBoxQuestionModel.getPathPrefix -> self._getString (line 54)
- MapBoxQuestionModel.setPathPrefix -> self._setString (line 57)
- MapBoxQuestionModel.getShowIcons -> self._getBool (line 60)
- MapBoxQuestionModel.setShowIcons -> self._setBool (line 63)
- MapBoxQuestionModel.getQuestionId -> self._getString (line 66)
- MapBoxQuestionModel.setQuestionId -> self._setString (line 69)
- MapBoxQuestionModel.getTitleParams -> self._getArray (line 72)
- MapBoxQuestionModel.setTitleParams -> self._setArray (line 75)
- MapBoxQuestionModel._initialize -> super()._initialize (line 82)
- MapBoxQuestionModel._initialize -> super (line 82)
- MapBoxQuestionModel._initialize -> self._addViewModelProperty (line 83)
- MapBoxQuestionModel._initialize -> MapBoxAnswersModel (line 83)
- MapBoxQuestionModel._initialize -> self._addViewModelProperty (line 84)
- MapBoxQuestionModel._initialize -> UserListModel (line 84)
- MapBoxQuestionModel._initialize -> self._addStringProperty (line 85)
- MapBoxQuestionModel._initialize -> self._addStringProperty (line 86)
- MapBoxQuestionModel._initialize -> self._addStringProperty (line 87)
- MapBoxQuestionModel._initialize -> self._addBoolProperty (line 88)
- MapBoxQuestionModel._initialize -> self._addStringProperty (line 89)
- MapBoxQuestionModel._initialize -> self._addArrayProperty (line 90)
- MapBoxQuestionModel._initialize -> Array (line 90)

## Attribute access

- super().__init__ [LOAD] (line 23)
- self._getViewModel [LOAD] (line 27)
- self._getViewModel [LOAD] (line 35)
- self._getString [LOAD] (line 42)
- self._setString [LOAD] (line 45)
- value.value [LOAD] (line 45)
- self._getString [LOAD] (line 48)
- self._setString [LOAD] (line 51)
- self._getString [LOAD] (line 54)
- self._setString [LOAD] (line 57)
- self._getBool [LOAD] (line 60)
- self._setBool [LOAD] (line 63)
- self._getString [LOAD] (line 66)
- self._setString [LOAD] (line 69)
- self._getArray [LOAD] (line 72)
- self._setArray [LOAD] (line 75)
- super()._initialize [LOAD] (line 82)
- self._addViewModelProperty [LOAD] (line 83)
- self._addViewModelProperty [LOAD] (line 84)
- self._addStringProperty [LOAD] (line 85)
- self._addStringProperty [LOAD] (line 86)
- self._addStringProperty [LOAD] (line 87)
- self._addBoolProperty [LOAD] (line 88)
- self._addStringProperty [LOAD] (line 89)
- self._addArrayProperty [LOAD] (line 90)

## Control flow and exception handling

- RETURN in MapBoxQuestionModel.answers (line 27)
- RETURN in MapBoxQuestionModel.getAnswersType (line 31)
- RETURN in MapBoxQuestionModel.options (line 35)
- RETURN in MapBoxQuestionModel.getOptionsType (line 39)
- RETURN in MapBoxQuestionModel.getType (line 42)
- RETURN in MapBoxQuestionModel.getImagePath (line 48)
- RETURN in MapBoxQuestionModel.getPathPrefix (line 54)
- RETURN in MapBoxQuestionModel.getShowIcons (line 60)
- RETURN in MapBoxQuestionModel.getQuestionId (line 66)
- RETURN in MapBoxQuestionModel.getTitleParams (line 72)
- RETURN in MapBoxQuestionModel.getTitleParamsType (line 79)

## Name references

- super in MapBoxQuestionModel.__init__ (line 23)
- MapBoxQuestionModel in MapBoxQuestionModel.__init__ (line 23)
- self in MapBoxQuestionModel.__init__ (line 23)
- properties in MapBoxQuestionModel.__init__ (line 23)
- commands in MapBoxQuestionModel.__init__ (line 23)
- self in MapBoxQuestionModel.answers (line 27)
- MapBoxAnswersModel in MapBoxQuestionModel.getAnswersType (line 31)
- self in MapBoxQuestionModel.options (line 35)
- MapBoxOptionModel in MapBoxQuestionModel.getOptionsType (line 39)
- QuestionType in MapBoxQuestionModel.getType (line 42)
- self in MapBoxQuestionModel.getType (line 42)
- self in MapBoxQuestionModel.setType (line 45)
- value in MapBoxQuestionModel.setType (line 45)
- self in MapBoxQuestionModel.getImagePath (line 48)
- self in MapBoxQuestionModel.setImagePath (line 51)
- value in MapBoxQuestionModel.setImagePath (line 51)
- self in MapBoxQuestionModel.getPathPrefix (line 54)
- self in MapBoxQuestionModel.setPathPrefix (line 57)
- value in MapBoxQuestionModel.setPathPrefix (line 57)
- self in MapBoxQuestionModel.getShowIcons (line 60)
- self in MapBoxQuestionModel.setShowIcons (line 63)
- value in MapBoxQuestionModel.setShowIcons (line 63)
- self in MapBoxQuestionModel.getQuestionId (line 66)
- self in MapBoxQuestionModel.setQuestionId (line 69)
- value in MapBoxQuestionModel.setQuestionId (line 69)
- self in MapBoxQuestionModel.getTitleParams (line 72)
- self in MapBoxQuestionModel.setTitleParams (line 75)
- value in MapBoxQuestionModel.setTitleParams (line 75)
- unicode in MapBoxQuestionModel.getTitleParamsType (line 79)
- super in MapBoxQuestionModel._initialize (line 82)
- MapBoxQuestionModel in MapBoxQuestionModel._initialize (line 82)
- self in MapBoxQuestionModel._initialize (line 82)
- self in MapBoxQuestionModel._initialize (line 83)
- MapBoxAnswersModel in MapBoxQuestionModel._initialize (line 83)
- self in MapBoxQuestionModel._initialize (line 84)
- UserListModel in MapBoxQuestionModel._initialize (line 84)
- self in MapBoxQuestionModel._initialize (line 85)
- self in MapBoxQuestionModel._initialize (line 86)
- self in MapBoxQuestionModel._initialize (line 87)
- self in MapBoxQuestionModel._initialize (line 88)
- False in MapBoxQuestionModel._initialize (line 88)
- self in MapBoxQuestionModel._initialize (line 89)
- self in MapBoxQuestionModel._initialize (line 90)
- Array in MapBoxQuestionModel._initialize (line 90)
