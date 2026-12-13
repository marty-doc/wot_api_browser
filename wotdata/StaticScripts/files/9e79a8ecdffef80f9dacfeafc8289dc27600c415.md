# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.pyc
- Source type: loose
- Package: 
- SHA-1: c822e3d6fb29384293a6314a74549baf3ceb45ac
- Status: **BYTECODE_DECOMPILED**
- Module: crew_widget_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- SlotSizeMode — class (line 7)
  - Bases: IntEnum
- SlotSizeMode.DEFAULT — assignment (line 8)
- SlotSizeMode.COMPACT — assignment (line 9)
- CrewWidgetModel — class (line 12)
  - Bases: ViewModel
- CrewWidgetModel.__slots__ — assignment (line 13)
- CrewWidgetModel.__init__ — method (line 15)
  - Arguments: self; properties; commands
  - Defaults: Num(n=12); Num(n=3)
- CrewWidgetModel.buttonsBar — property (line 18)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- CrewWidgetModel.getButtonsBarType — staticmethod (line 22)
  - Decorators: Name(id='staticmethod', ctx=Load())
- CrewWidgetModel.getVehicleName — method (line 26)
  - Arguments: self
- CrewWidgetModel.setVehicleName — method (line 29)
  - Arguments: self; value
- CrewWidgetModel.getVehicleType — method (line 32)
  - Arguments: self
- CrewWidgetModel.setVehicleType — method (line 35)
  - Arguments: self; value
- CrewWidgetModel.getNation — method (line 38)
  - Arguments: self
- CrewWidgetModel.setNation — method (line 41)
  - Arguments: self; value
- CrewWidgetModel.getSelectedSlotIdx — method (line 44)
  - Arguments: self
- CrewWidgetModel.setSelectedSlotIdx — method (line 47)
  - Arguments: self; value
- CrewWidgetModel.getSlots — method (line 50)
  - Arguments: self
- CrewWidgetModel.setSlots — method (line 53)
  - Arguments: self; value
- CrewWidgetModel.getSlotsType — staticmethod (line 56)
  - Decorators: Name(id='staticmethod', ctx=Load())
- CrewWidgetModel.getIsDisabled — method (line 60)
  - Arguments: self
- CrewWidgetModel.setIsDisabled — method (line 63)
  - Arguments: self; value
- CrewWidgetModel.getHasDog — method (line 66)
  - Arguments: self
- CrewWidgetModel.setHasDog — method (line 69)
  - Arguments: self; value
- CrewWidgetModel.getCurrentLayoutID — method (line 72)
  - Arguments: self
- CrewWidgetModel.setCurrentLayoutID — method (line 75)
  - Arguments: self; value
- CrewWidgetModel.getPreviousLayoutID — method (line 78)
  - Arguments: self
- CrewWidgetModel.setPreviousLayoutID — method (line 81)
  - Arguments: self; value
- CrewWidgetModel.getIsCrewLocked — method (line 84)
  - Arguments: self
- CrewWidgetModel.setIsCrewLocked — method (line 87)
  - Arguments: self; value
- CrewWidgetModel.getSlotSizeMode — method (line 90)
  - Arguments: self
- CrewWidgetModel.setSlotSizeMode — method (line 93)
  - Arguments: self; value
- CrewWidgetModel._initialize — method (line 96)
  - Arguments: self

## Imports and inheritance

- crew_widget_model -> enum (IMPORTS, line 2)
- crew_widget_model -> frameworks.wulf (IMPORTS, line 3)
- crew_widget_model -> gui.impl.gen.view_models.views.lobby.crew.common.buttons_bar_model (IMPORTS, line 4)
- crew_widget_model -> gui.impl.gen.view_models.views.lobby.crew.common.crew_widget_slot_model (IMPORTS, line 5)
- crew_widget_model.SlotSizeMode -> IntEnum (INHERITS, line 7)
- crew_widget_model.CrewWidgetModel -> ViewModel (INHERITS, line 12)

## Function and method calls

- CrewWidgetModel.__init__ -> super().__init__ (line 16)
- CrewWidgetModel.__init__ -> super (line 16)
- CrewWidgetModel.buttonsBar -> self._getViewModel (line 20)
- CrewWidgetModel.getVehicleName -> self._getString (line 27)
- CrewWidgetModel.setVehicleName -> self._setString (line 30)
- CrewWidgetModel.getVehicleType -> self._getString (line 33)
- CrewWidgetModel.setVehicleType -> self._setString (line 36)
- CrewWidgetModel.getNation -> self._getString (line 39)
- CrewWidgetModel.setNation -> self._setString (line 42)
- CrewWidgetModel.getSelectedSlotIdx -> self._getNumber (line 45)
- CrewWidgetModel.setSelectedSlotIdx -> self._setNumber (line 48)
- CrewWidgetModel.getSlots -> self._getArray (line 51)
- CrewWidgetModel.setSlots -> self._setArray (line 54)
- CrewWidgetModel.getIsDisabled -> self._getBool (line 61)
- CrewWidgetModel.setIsDisabled -> self._setBool (line 64)
- CrewWidgetModel.getHasDog -> self._getBool (line 67)
- CrewWidgetModel.setHasDog -> self._setBool (line 70)
- CrewWidgetModel.getCurrentLayoutID -> self._getNumber (line 73)
- CrewWidgetModel.setCurrentLayoutID -> self._setNumber (line 76)
- CrewWidgetModel.getPreviousLayoutID -> self._getNumber (line 79)
- CrewWidgetModel.setPreviousLayoutID -> self._setNumber (line 82)
- CrewWidgetModel.getIsCrewLocked -> self._getBool (line 85)
- CrewWidgetModel.setIsCrewLocked -> self._setBool (line 88)
- CrewWidgetModel.getSlotSizeMode -> SlotSizeMode (line 91)
- CrewWidgetModel.getSlotSizeMode -> self._getNumber (line 91)
- CrewWidgetModel.setSlotSizeMode -> self._setNumber (line 94)
- CrewWidgetModel._initialize -> super()._initialize (line 97)
- CrewWidgetModel._initialize -> super (line 97)
- CrewWidgetModel._initialize -> self._addViewModelProperty (line 98)
- CrewWidgetModel._initialize -> ButtonsBarModel (line 98)
- CrewWidgetModel._initialize -> self._addStringProperty (line 99)
- CrewWidgetModel._initialize -> self._addStringProperty (line 100)
- CrewWidgetModel._initialize -> self._addStringProperty (line 101)
- CrewWidgetModel._initialize -> self._addNumberProperty (line 102)
- CrewWidgetModel._initialize -> self._addArrayProperty (line 103)
- CrewWidgetModel._initialize -> Array (line 103)
- CrewWidgetModel._initialize -> self._addBoolProperty (line 104)
- CrewWidgetModel._initialize -> self._addBoolProperty (line 105)
- CrewWidgetModel._initialize -> self._addNumberProperty (line 106)
- CrewWidgetModel._initialize -> self._addNumberProperty (line 107)
- CrewWidgetModel._initialize -> self._addBoolProperty (line 108)
- CrewWidgetModel._initialize -> self._addNumberProperty (line 109)
- CrewWidgetModel._initialize -> self._addCommand (line 110)
- CrewWidgetModel._initialize -> self._addCommand (line 111)
- CrewWidgetModel._initialize -> self._addCommand (line 112)

## Attribute access

- super().__init__ [LOAD] (line 16)
- self._getViewModel [LOAD] (line 20)
- self._getString [LOAD] (line 27)
- self._setString [LOAD] (line 30)
- self._getString [LOAD] (line 33)
- self._setString [LOAD] (line 36)
- self._getString [LOAD] (line 39)
- self._setString [LOAD] (line 42)
- self._getNumber [LOAD] (line 45)
- self._setNumber [LOAD] (line 48)
- self._getArray [LOAD] (line 51)
- self._setArray [LOAD] (line 54)
- self._getBool [LOAD] (line 61)
- self._setBool [LOAD] (line 64)
- self._getBool [LOAD] (line 67)
- self._setBool [LOAD] (line 70)
- self._getNumber [LOAD] (line 73)
- self._setNumber [LOAD] (line 76)
- self._getNumber [LOAD] (line 79)
- self._setNumber [LOAD] (line 82)
- self._getBool [LOAD] (line 85)
- self._setBool [LOAD] (line 88)
- self._getNumber [LOAD] (line 91)
- self._setNumber [LOAD] (line 94)
- value.value [LOAD] (line 94)
- super()._initialize [LOAD] (line 97)
- self._addViewModelProperty [LOAD] (line 98)
- self._addStringProperty [LOAD] (line 99)
- self._addStringProperty [LOAD] (line 100)
- self._addStringProperty [LOAD] (line 101)
- self._addNumberProperty [LOAD] (line 102)
- self._addArrayProperty [LOAD] (line 103)
- self._addBoolProperty [LOAD] (line 104)
- self._addBoolProperty [LOAD] (line 105)
- self._addNumberProperty [LOAD] (line 106)
- self._addNumberProperty [LOAD] (line 107)
- self._addBoolProperty [LOAD] (line 108)
- self._addNumberProperty [LOAD] (line 109)
- self.onSlotClick [STORE] (line 110)
- self._addCommand [LOAD] (line 110)
- self.onChangeCrewClick [STORE] (line 111)
- self._addCommand [LOAD] (line 111)
- self.onDogMoreInfoClick [STORE] (line 112)
- self._addCommand [LOAD] (line 112)

## Control flow and exception handling

- RETURN in CrewWidgetModel.buttonsBar (line 20)
- RETURN in CrewWidgetModel.getButtonsBarType (line 24)
- RETURN in CrewWidgetModel.getVehicleName (line 27)
- RETURN in CrewWidgetModel.getVehicleType (line 33)
- RETURN in CrewWidgetModel.getNation (line 39)
- RETURN in CrewWidgetModel.getSelectedSlotIdx (line 45)
- RETURN in CrewWidgetModel.getSlots (line 51)
- RETURN in CrewWidgetModel.getSlotsType (line 58)
- RETURN in CrewWidgetModel.getIsDisabled (line 61)
- RETURN in CrewWidgetModel.getHasDog (line 67)
- RETURN in CrewWidgetModel.getCurrentLayoutID (line 73)
- RETURN in CrewWidgetModel.getPreviousLayoutID (line 79)
- RETURN in CrewWidgetModel.getIsCrewLocked (line 85)
- RETURN in CrewWidgetModel.getSlotSizeMode (line 91)
- ATTRIBUTE_ASSIGNMENT in CrewWidgetModel._initialize (line 110)
- ATTRIBUTE_ASSIGNMENT in CrewWidgetModel._initialize (line 111)
- ATTRIBUTE_ASSIGNMENT in CrewWidgetModel._initialize (line 112)

## Name references

- super in CrewWidgetModel.__init__ (line 16)
- CrewWidgetModel in CrewWidgetModel.__init__ (line 16)
- self in CrewWidgetModel.__init__ (line 16)
- properties in CrewWidgetModel.__init__ (line 16)
- commands in CrewWidgetModel.__init__ (line 16)
- self in CrewWidgetModel.buttonsBar (line 20)
- ButtonsBarModel in CrewWidgetModel.getButtonsBarType (line 24)
- self in CrewWidgetModel.getVehicleName (line 27)
- self in CrewWidgetModel.setVehicleName (line 30)
- value in CrewWidgetModel.setVehicleName (line 30)
- self in CrewWidgetModel.getVehicleType (line 33)
- self in CrewWidgetModel.setVehicleType (line 36)
- value in CrewWidgetModel.setVehicleType (line 36)
- self in CrewWidgetModel.getNation (line 39)
- self in CrewWidgetModel.setNation (line 42)
- value in CrewWidgetModel.setNation (line 42)
- self in CrewWidgetModel.getSelectedSlotIdx (line 45)
- self in CrewWidgetModel.setSelectedSlotIdx (line 48)
- value in CrewWidgetModel.setSelectedSlotIdx (line 48)
- self in CrewWidgetModel.getSlots (line 51)
- self in CrewWidgetModel.setSlots (line 54)
- value in CrewWidgetModel.setSlots (line 54)
- CrewWidgetSlotModel in CrewWidgetModel.getSlotsType (line 58)
- self in CrewWidgetModel.getIsDisabled (line 61)
- self in CrewWidgetModel.setIsDisabled (line 64)
- value in CrewWidgetModel.setIsDisabled (line 64)
- self in CrewWidgetModel.getHasDog (line 67)
- self in CrewWidgetModel.setHasDog (line 70)
- value in CrewWidgetModel.setHasDog (line 70)
- self in CrewWidgetModel.getCurrentLayoutID (line 73)
- self in CrewWidgetModel.setCurrentLayoutID (line 76)
- value in CrewWidgetModel.setCurrentLayoutID (line 76)
- self in CrewWidgetModel.getPreviousLayoutID (line 79)
- self in CrewWidgetModel.setPreviousLayoutID (line 82)
- value in CrewWidgetModel.setPreviousLayoutID (line 82)
- self in CrewWidgetModel.getIsCrewLocked (line 85)
- self in CrewWidgetModel.setIsCrewLocked (line 88)
- value in CrewWidgetModel.setIsCrewLocked (line 88)
- SlotSizeMode in CrewWidgetModel.getSlotSizeMode (line 91)
- self in CrewWidgetModel.getSlotSizeMode (line 91)
- self in CrewWidgetModel.setSlotSizeMode (line 94)
- value in CrewWidgetModel.setSlotSizeMode (line 94)
- super in CrewWidgetModel._initialize (line 97)
- CrewWidgetModel in CrewWidgetModel._initialize (line 97)
- self in CrewWidgetModel._initialize (line 97)
- self in CrewWidgetModel._initialize (line 98)
- ButtonsBarModel in CrewWidgetModel._initialize (line 98)
- self in CrewWidgetModel._initialize (line 99)
- self in CrewWidgetModel._initialize (line 100)
- self in CrewWidgetModel._initialize (line 101)
- self in CrewWidgetModel._initialize (line 102)
- self in CrewWidgetModel._initialize (line 103)
- Array in CrewWidgetModel._initialize (line 103)
- self in CrewWidgetModel._initialize (line 104)
- False in CrewWidgetModel._initialize (line 104)
- self in CrewWidgetModel._initialize (line 105)
- False in CrewWidgetModel._initialize (line 105)
- self in CrewWidgetModel._initialize (line 106)
- self in CrewWidgetModel._initialize (line 107)
- self in CrewWidgetModel._initialize (line 108)
- False in CrewWidgetModel._initialize (line 108)
- self in CrewWidgetModel._initialize (line 109)
- self in CrewWidgetModel._initialize (line 110)
- self in CrewWidgetModel._initialize (line 110)
- self in CrewWidgetModel._initialize (line 111)
- self in CrewWidgetModel._initialize (line 111)
- self in CrewWidgetModel._initialize (line 112)
- self in CrewWidgetModel._initialize (line 112)
