# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_preview/top_panel/top_panel_tabs_model.pyc
- Source type: loose
- Package: 
- SHA-1: e5dab66ddc55cb9133abcaa5570388a73d9e4096
- Status: **BYTECODE_DECOMPILED**
- Module: top_panel_tabs_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- TabID — class (line 5)
  - Bases: IntEnum
- TabID.NONE — assignment (line 6)
- TabID.VEHICLE — assignment (line 7)
- TabID.STYLE — assignment (line 8)
- TabID.BASE_VEHICLE — assignment (line 9)
- TabID.PERSONAL_NUMBER_VEHICLE — assignment (line 10)
- TopPanelTabsModel — class (line 13)
  - Bases: ViewModel
- TopPanelTabsModel.__slots__ — assignment (line 14)
- TopPanelTabsModel.__init__ — method (line 16)
  - Arguments: self; properties; commands
  - Defaults: Num(n=3); Num(n=1)
- TopPanelTabsModel.getTabIDs — method (line 19)
  - Arguments: self
- TopPanelTabsModel.setTabIDs — method (line 22)
  - Arguments: self; value
- TopPanelTabsModel.getTabIDsType — staticmethod (line 25)
  - Decorators: Name(id='staticmethod', ctx=Load())
- TopPanelTabsModel.getTabCustomNames — method (line 29)
  - Arguments: self
- TopPanelTabsModel.setTabCustomNames — method (line 32)
  - Arguments: self; value
- TopPanelTabsModel.getTabCustomNamesType — staticmethod (line 35)
  - Decorators: Name(id='staticmethod', ctx=Load())
- TopPanelTabsModel.getCurrentTabID — method (line 39)
  - Arguments: self
- TopPanelTabsModel.setCurrentTabID — method (line 42)
  - Arguments: self; value
- TopPanelTabsModel._initialize — method (line 45)
  - Arguments: self

## Imports and inheritance

- top_panel_tabs_model -> enum (IMPORTS, line 2)
- top_panel_tabs_model -> frameworks.wulf (IMPORTS, line 3)
- top_panel_tabs_model.TabID -> IntEnum (INHERITS, line 5)
- top_panel_tabs_model.TopPanelTabsModel -> ViewModel (INHERITS, line 13)

## Function and method calls

- TopPanelTabsModel.__init__ -> super().__init__ (line 17)
- TopPanelTabsModel.__init__ -> super (line 17)
- TopPanelTabsModel.getTabIDs -> self._getArray (line 20)
- TopPanelTabsModel.setTabIDs -> self._setArray (line 23)
- TopPanelTabsModel.getTabCustomNames -> self._getArray (line 30)
- TopPanelTabsModel.setTabCustomNames -> self._setArray (line 33)
- TopPanelTabsModel.getCurrentTabID -> TabID (line 40)
- TopPanelTabsModel.getCurrentTabID -> self._getNumber (line 40)
- TopPanelTabsModel.setCurrentTabID -> self._setNumber (line 43)
- TopPanelTabsModel._initialize -> super()._initialize (line 46)
- TopPanelTabsModel._initialize -> super (line 46)
- TopPanelTabsModel._initialize -> self._addArrayProperty (line 47)
- TopPanelTabsModel._initialize -> Array (line 47)
- TopPanelTabsModel._initialize -> self._addArrayProperty (line 48)
- TopPanelTabsModel._initialize -> Array (line 48)
- TopPanelTabsModel._initialize -> self._addNumberProperty (line 49)
- TopPanelTabsModel._initialize -> self._addCommand (line 50)

## Attribute access

- super().__init__ [LOAD] (line 17)
- self._getArray [LOAD] (line 20)
- self._setArray [LOAD] (line 23)
- self._getArray [LOAD] (line 30)
- self._setArray [LOAD] (line 33)
- self._getNumber [LOAD] (line 40)
- self._setNumber [LOAD] (line 43)
- value.value [LOAD] (line 43)
- super()._initialize [LOAD] (line 46)
- self._addArrayProperty [LOAD] (line 47)
- self._addArrayProperty [LOAD] (line 48)
- self._addNumberProperty [LOAD] (line 49)
- self.onTabChanged [STORE] (line 50)
- self._addCommand [LOAD] (line 50)

## Control flow and exception handling

- RETURN in TopPanelTabsModel.getTabIDs (line 20)
- RETURN in TopPanelTabsModel.getTabIDsType (line 27)
- RETURN in TopPanelTabsModel.getTabCustomNames (line 30)
- RETURN in TopPanelTabsModel.getTabCustomNamesType (line 37)
- RETURN in TopPanelTabsModel.getCurrentTabID (line 40)
- ATTRIBUTE_ASSIGNMENT in TopPanelTabsModel._initialize (line 50)

## Name references

- super in TopPanelTabsModel.__init__ (line 17)
- TopPanelTabsModel in TopPanelTabsModel.__init__ (line 17)
- self in TopPanelTabsModel.__init__ (line 17)
- properties in TopPanelTabsModel.__init__ (line 17)
- commands in TopPanelTabsModel.__init__ (line 17)
- self in TopPanelTabsModel.getTabIDs (line 20)
- self in TopPanelTabsModel.setTabIDs (line 23)
- value in TopPanelTabsModel.setTabIDs (line 23)
- TabID in TopPanelTabsModel.getTabIDsType (line 27)
- self in TopPanelTabsModel.getTabCustomNames (line 30)
- self in TopPanelTabsModel.setTabCustomNames (line 33)
- value in TopPanelTabsModel.setTabCustomNames (line 33)
- unicode in TopPanelTabsModel.getTabCustomNamesType (line 37)
- TabID in TopPanelTabsModel.getCurrentTabID (line 40)
- self in TopPanelTabsModel.getCurrentTabID (line 40)
- self in TopPanelTabsModel.setCurrentTabID (line 43)
- value in TopPanelTabsModel.setCurrentTabID (line 43)
- super in TopPanelTabsModel._initialize (line 46)
- TopPanelTabsModel in TopPanelTabsModel._initialize (line 46)
- self in TopPanelTabsModel._initialize (line 46)
- self in TopPanelTabsModel._initialize (line 47)
- Array in TopPanelTabsModel._initialize (line 47)
- self in TopPanelTabsModel._initialize (line 48)
- Array in TopPanelTabsModel._initialize (line 48)
- self in TopPanelTabsModel._initialize (line 49)
- self in TopPanelTabsModel._initialize (line 50)
- self in TopPanelTabsModel._initialize (line 50)
