# Static script analysis

- Source: scripts/client/gui/pet_system/requester.pyc
- Source type: loose
- Package: 
- SHA-1: 489b88d6e6a3005ba117ae59b3dec26890710476
- Status: **BYTECODE_DECOMPILED**
- Module: requester

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PetID — assignment (line 11)
- EventID — assignment (line 12)
- NameID — assignment (line 13)
- BonusID — assignment (line 14)
- Synergy — assignment (line 15)
- SynergyLevel — assignment (line 16)
- _logger — assignment (line 17)
- INVALID_PET_ID — assignment (line 18)
- INVALID_EVENT_ID — assignment (line 19)
- PetRequesterRequester — class (line 21)
  - Bases: AbstractSyncDataRequester; IPetSystemRequester
- PetRequesterRequester.dataKey — assignment (line 22)
- PetRequesterRequester.isPetUnlocked — method (line 24)
  - Arguments: self; petID
- PetRequesterRequester.getActivePetID — method (line 27)
  - Arguments: self
- PetRequesterRequester.getActiveEventID — method (line 30)
  - Arguments: self
- PetRequesterRequester.getActiveEventID.eventsData — assignment (line 31)
- PetRequesterRequester.getUnlockedPetIDs — method (line 34)
  - Arguments: self
- PetRequesterRequester.getStateBehavior — method (line 37)
  - Arguments: self
- PetRequesterRequester.getSelectedName — method (line 40)
  - Arguments: self; petID
- PetRequesterRequester.getBonuses — method (line 43)
  - Arguments: self
- PetRequesterRequester.getActiveBonus — method (line 46)
  - Arguments: self
- PetRequesterRequester.getAppliedBonusCount — method (line 49)
  - Arguments: self
- PetRequesterRequester.getSynergyPoints — method (line 52)
  - Arguments: self; petID
- PetRequesterRequester.getSynergyLevel — method (line 55)
  - Arguments: self; petID
- PetRequesterRequester.getFirstClickedSynergyPets — method (line 58)
  - Arguments: self
- PetRequesterRequester.__getSynergyStorage — method (line 61)
  - Arguments: self; petID
- PetRequesterRequester._requestCache — method (line 64)
  - Arguments: self; callback
  - Defaults: Name(id='None', ctx=Load())
- PetRequesterRequester._preprocessValidData — method (line 67)
  - Arguments: self; data
- PetRequesterRequester._preprocessValidData.petData — assignment (line 68)
- PetRequesterRequester._preprocessValidData.result — assignment (line 69)

## Imports and inheritance

- requester -> logging (IMPORTS, line 2)
- requester -> typing (IMPORTS, line 3)
- requester -> BigWorld (IMPORTS, line 4)
- requester -> gui.pet_system.constants (IMPORTS, line 5)
- requester -> gui.shared.utils.requesters.abstract (IMPORTS, line 6)
- requester -> pet_system_common.pet_constants (IMPORTS, line 7)
- requester -> skeletons.gui.shared.utils.requesters (IMPORTS, line 8)
- requester -> typing (IMPORTS, line 10)
- requester.PetRequesterRequester -> AbstractSyncDataRequester (INHERITS, line 21)
- requester.PetRequesterRequester -> IPetSystemRequester (INHERITS, line 21)

## Function and method calls

- requester -> logging.getLogger (line 17)
- PetRequesterRequester.isPetUnlocked -> self.getCacheValue (line 25)
- PetRequesterRequester.isPetUnlocked -> list (line 25)
- PetRequesterRequester.getActivePetID -> self.getCacheValue (line 28)
- PetRequesterRequester.getActiveEventID -> self.getCacheValue (line 31)
- PetRequesterRequester.getActiveEventID -> eventsData.get (line 32)
- PetRequesterRequester.getUnlockedPetIDs -> self.getCacheValue (line 35)
- PetRequesterRequester.getUnlockedPetIDs -> list (line 35)
- PetRequesterRequester.getStateBehavior -> self.getCacheValue (line 38)
- PetRequesterRequester.getSelectedName -> self.getCacheValue().get().get (line 41)
- PetRequesterRequester.getSelectedName -> self.getCacheValue().get (line 41)
- PetRequesterRequester.getSelectedName -> self.getCacheValue (line 41)
- PetRequesterRequester.getBonuses -> self.getCacheValue (line 44)
- PetRequesterRequester.getActiveBonus -> self.getBonuses().get (line 47)
- PetRequesterRequester.getActiveBonus -> self.getBonuses (line 47)
- PetRequesterRequester.getAppliedBonusCount -> self.getBonuses().get (line 50)
- PetRequesterRequester.getAppliedBonusCount -> self.getBonuses (line 50)
- PetRequesterRequester.getSynergyPoints -> self.__getSynergyStorage().get (line 53)
- PetRequesterRequester.getSynergyPoints -> self.__getSynergyStorage (line 53)
- PetRequesterRequester.getSynergyLevel -> self.__getSynergyStorage().get (line 56)
- PetRequesterRequester.getSynergyLevel -> self.__getSynergyStorage (line 56)
- PetRequesterRequester.getFirstClickedSynergyPets -> self.getCacheValue (line 59)
- PetRequesterRequester.getFirstClickedSynergyPets -> set (line 59)
- PetRequesterRequester.__getSynergyStorage -> self.getCacheValue().get().get (line 62)
- PetRequesterRequester.__getSynergyStorage -> self.getCacheValue().get (line 62)
- PetRequesterRequester.__getSynergyStorage -> self.getCacheValue (line 62)
- PetRequesterRequester._requestCache -> BigWorld.player().petSystem.getCache (line 65)
- PetRequesterRequester._requestCache -> BigWorld.player (line 65)
- PetRequesterRequester._requestCache -> self._response (line 65)
- PetRequesterRequester._preprocessValidData -> data.get (line 68)
- PetRequesterRequester._preprocessValidData -> dict (line 69)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 9)
- logging.getLogger [LOAD] (line 17)
- self.getCacheValue [LOAD] (line 25)
- PS_PDATA_KEYS.UNLOCKED_PETS_IDS [LOAD] (line 25)
- self.getCacheValue [LOAD] (line 28)
- PS_PDATA_KEYS.ACTIVE_PETID [LOAD] (line 28)
- self.getCacheValue [LOAD] (line 31)
- PS_PDATA_KEYS.EVENTS_DATA [LOAD] (line 31)
- eventsData.get [LOAD] (line 32)
- PS_PDATA_KEYS.ACTIVE_EVENT [LOAD] (line 32)
- self.getCacheValue [LOAD] (line 35)
- PS_PDATA_KEYS.UNLOCKED_PETS_IDS [LOAD] (line 35)
- self.getCacheValue [LOAD] (line 38)
- PS_PDATA_KEYS.ACTIVE_STATE_BEHAVIOR [LOAD] (line 38)
- PetStateBehavior.BASIC [LOAD] (line 38)
- self.getCacheValue().get().get [LOAD] (line 41)
- self.getCacheValue().get [LOAD] (line 41)
- self.getCacheValue [LOAD] (line 41)
- PS_PDATA_KEYS.STORAGE [LOAD] (line 41)
- PS_PDATA_KEYS.SELECTED_NAME [LOAD] (line 41)
- self.getCacheValue [LOAD] (line 44)
- PS_PDATA_KEYS.BONUS [LOAD] (line 44)
- self.getBonuses().get [LOAD] (line 47)
- self.getBonuses [LOAD] (line 47)
- PS_PDATA_KEYS.ACTIVE_BONUS [LOAD] (line 47)
- self.getBonuses().get [LOAD] (line 50)
- self.getBonuses [LOAD] (line 50)
- PS_PDATA_KEYS.APPLIED_BONUSES [LOAD] (line 50)
- self.__getSynergyStorage().get [LOAD] (line 53)
- self.__getSynergyStorage [LOAD] (line 53)
- PS_PDATA_KEYS.SYNERGY_POINTS [LOAD] (line 53)
- self.__getSynergyStorage().get [LOAD] (line 56)
- self.__getSynergyStorage [LOAD] (line 56)
- PS_PDATA_KEYS.SYNERGY_LEVEL [LOAD] (line 56)
- self.getCacheValue [LOAD] (line 59)
- PS_PDATA_KEYS.SYNERGY_FIRST_CLICK [LOAD] (line 59)
- self.getCacheValue().get().get [LOAD] (line 62)
- self.getCacheValue().get [LOAD] (line 62)
- self.getCacheValue [LOAD] (line 62)
- PS_PDATA_KEYS.STORAGE [LOAD] (line 62)
- PS_PDATA_KEYS.SYNERGY_STORAGE [LOAD] (line 62)
- BigWorld.player().petSystem.getCache [LOAD] (line 65)
- BigWorld.player().petSystem [LOAD] (line 65)
- BigWorld.player [LOAD] (line 65)
- self._response [LOAD] (line 65)
- data.get [LOAD] (line 68)
- self.dataKey [LOAD] (line 68)

## Control flow and exception handling

- IF in requester (line 9)
- RETURN in PetRequesterRequester.isPetUnlocked (line 25)
- RETURN in PetRequesterRequester.getActivePetID (line 28)
- RETURN in PetRequesterRequester.getActiveEventID (line 32)
- RETURN in PetRequesterRequester.getUnlockedPetIDs (line 35)
- RETURN in PetRequesterRequester.getStateBehavior (line 38)
- RETURN in PetRequesterRequester.getSelectedName (line 41)
- RETURN in PetRequesterRequester.getBonuses (line 44)
- RETURN in PetRequesterRequester.getActiveBonus (line 47)
- RETURN in PetRequesterRequester.getAppliedBonusCount (line 50)
- RETURN in PetRequesterRequester.getSynergyPoints (line 53)
- RETURN in PetRequesterRequester.getSynergyLevel (line 56)
- RETURN in PetRequesterRequester.getFirstClickedSynergyPets (line 59)
- RETURN in PetRequesterRequester.__getSynergyStorage (line 62)
- RETURN in PetRequesterRequester._preprocessValidData (line 70)

## Name references

- typing in requester (line 9)
- int in requester (line 11)
- int in requester (line 12)
- int in requester (line 13)
- int in requester (line 14)
- int in requester (line 15)
- int in requester (line 16)
- logging in requester (line 17)
- __name__ in requester (line 17)
- PETS_SYSTEM_PDATA_KEY in PetRequesterRequester (line 22)
- petID in PetRequesterRequester.isPetUnlocked (line 25)
- self in PetRequesterRequester.isPetUnlocked (line 25)
- PS_PDATA_KEYS in PetRequesterRequester.isPetUnlocked (line 25)
- list in PetRequesterRequester.isPetUnlocked (line 25)
- self in PetRequesterRequester.getActivePetID (line 28)
- PS_PDATA_KEYS in PetRequesterRequester.getActivePetID (line 28)
- INVALID_PET_ID in PetRequesterRequester.getActivePetID (line 28)
- self in PetRequesterRequester.getActiveEventID (line 31)
- PS_PDATA_KEYS in PetRequesterRequester.getActiveEventID (line 31)
- eventsData in PetRequesterRequester.getActiveEventID (line 32)
- PS_PDATA_KEYS in PetRequesterRequester.getActiveEventID (line 32)
- INVALID_EVENT_ID in PetRequesterRequester.getActiveEventID (line 32)
- self in PetRequesterRequester.getUnlockedPetIDs (line 35)
- PS_PDATA_KEYS in PetRequesterRequester.getUnlockedPetIDs (line 35)
- list in PetRequesterRequester.getUnlockedPetIDs (line 35)
- self in PetRequesterRequester.getStateBehavior (line 38)
- PS_PDATA_KEYS in PetRequesterRequester.getStateBehavior (line 38)
- PetStateBehavior in PetRequesterRequester.getStateBehavior (line 38)
- self in PetRequesterRequester.getSelectedName (line 41)
- PS_PDATA_KEYS in PetRequesterRequester.getSelectedName (line 41)
- petID in PetRequesterRequester.getSelectedName (line 41)
- PS_PDATA_KEYS in PetRequesterRequester.getSelectedName (line 41)
- self in PetRequesterRequester.getBonuses (line 44)
- PS_PDATA_KEYS in PetRequesterRequester.getBonuses (line 44)
- self in PetRequesterRequester.getActiveBonus (line 47)
- PS_PDATA_KEYS in PetRequesterRequester.getActiveBonus (line 47)
- self in PetRequesterRequester.getAppliedBonusCount (line 50)
- PS_PDATA_KEYS in PetRequesterRequester.getAppliedBonusCount (line 50)
- self in PetRequesterRequester.getSynergyPoints (line 53)
- petID in PetRequesterRequester.getSynergyPoints (line 53)
- PS_PDATA_KEYS in PetRequesterRequester.getSynergyPoints (line 53)
- self in PetRequesterRequester.getSynergyLevel (line 56)
- petID in PetRequesterRequester.getSynergyLevel (line 56)
- PS_PDATA_KEYS in PetRequesterRequester.getSynergyLevel (line 56)
- self in PetRequesterRequester.getFirstClickedSynergyPets (line 59)
- PS_PDATA_KEYS in PetRequesterRequester.getFirstClickedSynergyPets (line 59)
- set in PetRequesterRequester.getFirstClickedSynergyPets (line 59)
- self in PetRequesterRequester.__getSynergyStorage (line 62)
- PS_PDATA_KEYS in PetRequesterRequester.__getSynergyStorage (line 62)
- petID in PetRequesterRequester.__getSynergyStorage (line 62)
- PS_PDATA_KEYS in PetRequesterRequester.__getSynergyStorage (line 62)
- BigWorld in PetRequesterRequester._requestCache (line 65)
- self in PetRequesterRequester._requestCache (line 65)
- resID in PetRequesterRequester._requestCache (line 65)
- value in PetRequesterRequester._requestCache (line 65)
- callback in PetRequesterRequester._requestCache (line 65)
- data in PetRequesterRequester._preprocessValidData (line 68)
- self in PetRequesterRequester._preprocessValidData (line 68)
- dict in PetRequesterRequester._preprocessValidData (line 69)
- petData in PetRequesterRequester._preprocessValidData (line 69)
- result in PetRequesterRequester._preprocessValidData (line 70)
