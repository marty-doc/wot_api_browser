# Static script analysis

- Source: scripts/client/gui/impl/lobby/crew/container_vews/common/base_personal_case_context.pyc
- Source type: loose
- Package: 
- SHA-1: 1036cb128b03305b0ff3ba1c3669a83b9e37176e
- Status: **BYTECODE_DECOMPILED**
- Module: base_personal_case_context

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BasePersonalCaseContext — class (line 12)
  - Bases: TankmanContext
- BasePersonalCaseContext.__slots__ — assignment (line 13)
- BasePersonalCaseContext._specialSounds — assignment (line 14)
- BasePersonalCaseContext.__init__ — method (line 16)
  - Arguments: self; tankmanID
- BasePersonalCaseContext.tankmanCurrentVehicle — property (line 24)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- BasePersonalCaseContext.tankmanNativeVehicle — property (line 28)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- BasePersonalCaseContext.retrainPrice — property (line 32)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- BasePersonalCaseContext.voiceoverParams — property (line 36)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- BasePersonalCaseContext.update — method (line 40)
  - Arguments: self; tankmanID
- BasePersonalCaseContext._getRetrainPrice — method (line 47)
  - Arguments: self
- BasePersonalCaseContext._getRetrainPrice.shop — assignment (line 48)
- BasePersonalCaseContext._getRetrainPrice.tankmanCost — assignment (line 49)
- BasePersonalCaseContext._getRetrainPrice.defTankmanCost — assignment (line 50)
- BasePersonalCaseContext._getRetrainPrice.credit — assignment (line 51)
- BasePersonalCaseContext._getRetrainPrice.defCredit — assignment (line 52)
- BasePersonalCaseContext._getRetrainPrice.gold — assignment (line 53)
- BasePersonalCaseContext._getRetrainPrice.defGold — assignment (line 54)
- BasePersonalCaseContext._getRetrainPrice.creditAction — assignment (line 55)
- BasePersonalCaseContext._getRetrainPrice.goldAction — assignment (line 56)
- BasePersonalCaseContext._getUniqueVoiceoverParams — method (line 59)
  - Arguments: self
- BasePersonalCaseContext._getUniqueVoiceoverParams.specialVoiceTag — assignment (line 60)

## Imports and inheritance

- base_personal_case_context -> typing (IMPORTS, line 2)
- base_personal_case_context -> gui.impl.lobby.container_views.base.context (IMPORTS, line 3)
- base_personal_case_context -> gui.shared.gui_items.gui_item_economics (IMPORTS, line 4)
- base_personal_case_context -> gui.shared.money (IMPORTS, line 5)
- base_personal_case_context -> helpers (IMPORTS, line 6)
- base_personal_case_context -> items.tankmen (IMPORTS, line 7)
- base_personal_case_context -> skeletons.gui.game_control (IMPORTS, line 8)
- base_personal_case_context -> typing (IMPORTS, line 10)
- base_personal_case_context.BasePersonalCaseContext -> TankmanContext (INHERITS, line 12)

## Function and method calls

- BasePersonalCaseContext -> dependency.descriptor (line 14)
- BasePersonalCaseContext.__init__ -> super().__init__ (line 21)
- BasePersonalCaseContext.__init__ -> super (line 21)
- BasePersonalCaseContext.update -> super().update (line 41)
- BasePersonalCaseContext.update -> super (line 41)
- BasePersonalCaseContext.update -> self.itemsCache.items.getVehicle (line 42)
- BasePersonalCaseContext.update -> self.itemsCache.items.getItemByCD (line 43)
- BasePersonalCaseContext.update -> self._getRetrainPrice (line 44)
- BasePersonalCaseContext.update -> self._getUniqueVoiceoverParams (line 45)
- BasePersonalCaseContext._getRetrainPrice -> ItemPrice (line 57)
- BasePersonalCaseContext._getRetrainPrice -> Money (line 57)
- BasePersonalCaseContext._getRetrainPrice -> Money (line 57)
- BasePersonalCaseContext._getUniqueVoiceoverParams -> getSpecialVoiceTag (line 60)
- BasePersonalCaseContext._getUniqueVoiceoverParams -> self._specialSounds.getVoiceoverByTankmanTagOrVehicle (line 61)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 9)
- dependency.descriptor [LOAD] (line 14)
- self._tankmanCurrentVehicle [STORE] (line 17)
- self._tankmanNativeVehicle [STORE] (line 18)
- self._retrainPrice [STORE] (line 19)
- self._voiceoverParams [STORE] (line 20)
- super().__init__ [LOAD] (line 21)
- self._tankmanCurrentVehicle [LOAD] (line 26)
- self._tankmanNativeVehicle [LOAD] (line 30)
- self._retrainPrice [LOAD] (line 34)
- self._voiceoverParams [LOAD] (line 38)
- super().update [LOAD] (line 41)
- self._tankmanCurrentVehicle [STORE] (line 42)
- self.itemsCache.items.getVehicle [LOAD] (line 42)
- self.itemsCache.items [LOAD] (line 42)
- self.itemsCache [LOAD] (line 42)
- self._tankman.vehicleInvID [LOAD] (line 42)
- self._tankman [LOAD] (line 42)
- self._tankmanNativeVehicle [STORE] (line 43)
- self.itemsCache.items.getItemByCD [LOAD] (line 43)
- self.itemsCache.items [LOAD] (line 43)
- self.itemsCache [LOAD] (line 43)
- self._tankman.vehicleNativeDescr.type.compactDescr [LOAD] (line 43)
- self._tankman.vehicleNativeDescr.type [LOAD] (line 43)
- self._tankman.vehicleNativeDescr [LOAD] (line 43)
- self._tankman [LOAD] (line 43)
- self._retrainPrice [STORE] (line 44)
- self._getRetrainPrice [LOAD] (line 44)
- self._voiceoverParams [STORE] (line 45)
- self._getUniqueVoiceoverParams [LOAD] (line 45)
- self.itemsCache.items.shop [LOAD] (line 48)
- self.itemsCache.items [LOAD] (line 48)
- self.itemsCache [LOAD] (line 48)
- shop.tankmanCost [LOAD] (line 49)
- shop.defaults.tankmanCost [LOAD] (line 50)
- shop.defaults [LOAD] (line 50)
- Currency.CREDITS [LOAD] (line 51)
- Currency.CREDITS [LOAD] (line 52)
- Currency.GOLD [LOAD] (line 53)
- Currency.GOLD [LOAD] (line 54)
- self.tankman [LOAD] (line 60)
- self._specialSounds [LOAD] (line 60)
- self._specialSounds.getVoiceoverByTankmanTagOrVehicle [LOAD] (line 61)
- self._specialSounds [LOAD] (line 61)

## Control flow and exception handling

- IF in base_personal_case_context (line 9)
- ATTRIBUTE_ASSIGNMENT in BasePersonalCaseContext.__init__ (line 17)
- ATTRIBUTE_ASSIGNMENT in BasePersonalCaseContext.__init__ (line 18)
- ATTRIBUTE_ASSIGNMENT in BasePersonalCaseContext.__init__ (line 19)
- ATTRIBUTE_ASSIGNMENT in BasePersonalCaseContext.__init__ (line 20)
- RETURN in BasePersonalCaseContext.__init__ (line 22)
- RETURN in BasePersonalCaseContext.tankmanCurrentVehicle (line 26)
- RETURN in BasePersonalCaseContext.tankmanNativeVehicle (line 30)
- RETURN in BasePersonalCaseContext.retrainPrice (line 34)
- RETURN in BasePersonalCaseContext.voiceoverParams (line 38)
- ATTRIBUTE_ASSIGNMENT in BasePersonalCaseContext.update (line 42)
- ATTRIBUTE_ASSIGNMENT in BasePersonalCaseContext.update (line 43)
- ATTRIBUTE_ASSIGNMENT in BasePersonalCaseContext.update (line 44)
- ATTRIBUTE_ASSIGNMENT in BasePersonalCaseContext.update (line 45)
- RETURN in BasePersonalCaseContext._getRetrainPrice (line 57)
- RETURN in BasePersonalCaseContext._getUniqueVoiceoverParams (line 61)

## Name references

- typing in base_personal_case_context (line 9)
- dependency in BasePersonalCaseContext (line 14)
- ISpecialSoundCtrl in BasePersonalCaseContext (line 14)
- self in BasePersonalCaseContext.__init__ (line 17)
- None in BasePersonalCaseContext.__init__ (line 17)
- self in BasePersonalCaseContext.__init__ (line 18)
- None in BasePersonalCaseContext.__init__ (line 18)
- self in BasePersonalCaseContext.__init__ (line 19)
- None in BasePersonalCaseContext.__init__ (line 19)
- self in BasePersonalCaseContext.__init__ (line 20)
- None in BasePersonalCaseContext.__init__ (line 20)
- super in BasePersonalCaseContext.__init__ (line 21)
- BasePersonalCaseContext in BasePersonalCaseContext.__init__ (line 21)
- self in BasePersonalCaseContext.__init__ (line 21)
- tankmanID in BasePersonalCaseContext.__init__ (line 21)
- self in BasePersonalCaseContext.tankmanCurrentVehicle (line 26)
- self in BasePersonalCaseContext.tankmanNativeVehicle (line 30)
- self in BasePersonalCaseContext.retrainPrice (line 34)
- self in BasePersonalCaseContext.voiceoverParams (line 38)
- super in BasePersonalCaseContext.update (line 41)
- BasePersonalCaseContext in BasePersonalCaseContext.update (line 41)
- self in BasePersonalCaseContext.update (line 41)
- tankmanID in BasePersonalCaseContext.update (line 41)
- self in BasePersonalCaseContext.update (line 42)
- self in BasePersonalCaseContext.update (line 42)
- self in BasePersonalCaseContext.update (line 42)
- self in BasePersonalCaseContext.update (line 43)
- self in BasePersonalCaseContext.update (line 43)
- self in BasePersonalCaseContext.update (line 43)
- self in BasePersonalCaseContext.update (line 44)
- self in BasePersonalCaseContext.update (line 44)
- self in BasePersonalCaseContext.update (line 45)
- self in BasePersonalCaseContext.update (line 45)
- self in BasePersonalCaseContext._getRetrainPrice (line 48)
- shop in BasePersonalCaseContext._getRetrainPrice (line 49)
- shop in BasePersonalCaseContext._getRetrainPrice (line 50)
- tankmanCost in BasePersonalCaseContext._getRetrainPrice (line 51)
- Currency in BasePersonalCaseContext._getRetrainPrice (line 51)
- defTankmanCost in BasePersonalCaseContext._getRetrainPrice (line 52)
- Currency in BasePersonalCaseContext._getRetrainPrice (line 52)
- tankmanCost in BasePersonalCaseContext._getRetrainPrice (line 53)
- Currency in BasePersonalCaseContext._getRetrainPrice (line 53)
- defTankmanCost in BasePersonalCaseContext._getRetrainPrice (line 54)
- Currency in BasePersonalCaseContext._getRetrainPrice (line 54)
- credit in BasePersonalCaseContext._getRetrainPrice (line 55)
- defCredit in BasePersonalCaseContext._getRetrainPrice (line 55)
- gold in BasePersonalCaseContext._getRetrainPrice (line 56)
- defGold in BasePersonalCaseContext._getRetrainPrice (line 56)
- ItemPrice in BasePersonalCaseContext._getRetrainPrice (line 57)
- Money in BasePersonalCaseContext._getRetrainPrice (line 57)
- creditAction in BasePersonalCaseContext._getRetrainPrice (line 57)
- credit in BasePersonalCaseContext._getRetrainPrice (line 57)
- None in BasePersonalCaseContext._getRetrainPrice (line 57)
- goldAction in BasePersonalCaseContext._getRetrainPrice (line 57)
- gold in BasePersonalCaseContext._getRetrainPrice (line 57)
- None in BasePersonalCaseContext._getRetrainPrice (line 57)
- Money in BasePersonalCaseContext._getRetrainPrice (line 57)
- creditAction in BasePersonalCaseContext._getRetrainPrice (line 57)
- defCredit in BasePersonalCaseContext._getRetrainPrice (line 57)
- None in BasePersonalCaseContext._getRetrainPrice (line 57)
- goldAction in BasePersonalCaseContext._getRetrainPrice (line 57)
- defGold in BasePersonalCaseContext._getRetrainPrice (line 57)
- None in BasePersonalCaseContext._getRetrainPrice (line 57)
- getSpecialVoiceTag in BasePersonalCaseContext._getUniqueVoiceoverParams (line 60)
- self in BasePersonalCaseContext._getUniqueVoiceoverParams (line 60)
- self in BasePersonalCaseContext._getUniqueVoiceoverParams (line 60)
- self in BasePersonalCaseContext._getUniqueVoiceoverParams (line 61)
- specialVoiceTag in BasePersonalCaseContext._getUniqueVoiceoverParams (line 61)
