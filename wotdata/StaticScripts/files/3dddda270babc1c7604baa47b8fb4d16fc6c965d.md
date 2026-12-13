# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/lobby/profile/QueuedVehicleDossierReceiver.py
- Source type: loose
- Package: 
- SHA-1: 2df7ff3c393d555e3ea74274898ffb2ef6da6fcd
- Status: **SOURCE_PARSED**
- Module: QueuedVehicleDossierReceiver

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- MIN_INTERVAL_BETWEEN_INVOKES — assignment (line 8)
- QueuedVehicleDossierReceiver — class (line 10)
  - Bases: object
- QueuedVehicleDossierReceiver.itemsCache — assignment (line 11)
- QueuedVehicleDossierReceiver.__init__ — method (line 13)
  - Arguments: self
- QueuedVehicleDossierReceiver.invoke — method (line 21)
  - Arguments: self; databaseID; vehicleID
- QueuedVehicleDossierReceiver.__requestData — method (line 27)
  - Arguments: self; databaseID; vehicleID
  - Decorators: Name(id='adisp_process', ctx=Load())
- QueuedVehicleDossierReceiver.__requestData.vehDossier — assignment (line 30)
- QueuedVehicleDossierReceiver.__requestData.dbId — assignment (line 37)
- QueuedVehicleDossierReceiver.__requestData.vehId — assignment (line 38)
- QueuedVehicleDossierReceiver.dispose — method (line 43)
  - Arguments: self

## Imports and inheritance

- QueuedVehicleDossierReceiver -> __future__ (IMPORTS, line 2)
- QueuedVehicleDossierReceiver -> Event (IMPORTS, line 3)
- QueuedVehicleDossierReceiver -> adisp (IMPORTS, line 4)
- QueuedVehicleDossierReceiver -> debug_utils (IMPORTS, line 5)
- QueuedVehicleDossierReceiver -> helpers (IMPORTS, line 6)
- QueuedVehicleDossierReceiver -> skeletons.gui.shared (IMPORTS, line 7)
- QueuedVehicleDossierReceiver.QueuedVehicleDossierReceiver -> object (INHERITS, line 10)

## Function and method calls

- QueuedVehicleDossierReceiver -> dependency.descriptor (line 11)
- QueuedVehicleDossierReceiver.__init__ -> super().__init__ (line 14)
- QueuedVehicleDossierReceiver.__init__ -> super (line 14)
- QueuedVehicleDossierReceiver.__init__ -> Event (line 18)
- QueuedVehicleDossierReceiver.invoke -> self.__requestData (line 25)
- QueuedVehicleDossierReceiver.__requestData -> self.itemsCache.items.requestUserVehicleDossier (line 30)
- QueuedVehicleDossierReceiver.__requestData -> int (line 30)
- QueuedVehicleDossierReceiver.__requestData -> self.onDataReceived (line 32)
- QueuedVehicleDossierReceiver.__requestData -> LOG_ERROR (line 34)
- QueuedVehicleDossierReceiver.__requestData -> self.invoke (line 40)

## Attribute access

- dependency.descriptor [LOAD] (line 11)
- super().__init__ [LOAD] (line 14)
- self.__isUnderRequesting [STORE] (line 15)
- self.__queuedVehicleData [STORE] (line 16)
- self.__lastInvokeTime [STORE] (line 17)
- self.onDataReceived [STORE] (line 18)
- self.__isUnderRequesting [LOAD] (line 22)
- self.__queuedVehicleData [STORE] (line 23)
- self.__requestData [LOAD] (line 25)
- self.__isUnderRequesting [STORE] (line 29)
- self.itemsCache.items.requestUserVehicleDossier [LOAD] (line 30)
- self.itemsCache.items [LOAD] (line 30)
- self.itemsCache [LOAD] (line 30)
- self.onDataReceived [LOAD] (line 32)
- self.__isUnderRequesting [STORE] (line 35)
- self.__queuedVehicleData [LOAD] (line 36)
- self.__queuedVehicleData [LOAD] (line 37)
- self.__queuedVehicleData [LOAD] (line 38)
- self.__queuedVehicleData [STORE] (line 39)
- self.invoke [LOAD] (line 40)
- self.__queuedVehicleData [STORE] (line 44)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in QueuedVehicleDossierReceiver.__init__ (line 15)
- ATTRIBUTE_ASSIGNMENT in QueuedVehicleDossierReceiver.__init__ (line 16)
- ATTRIBUTE_ASSIGNMENT in QueuedVehicleDossierReceiver.__init__ (line 17)
- ATTRIBUTE_ASSIGNMENT in QueuedVehicleDossierReceiver.__init__ (line 18)
- RETURN in QueuedVehicleDossierReceiver.__init__ (line 19)
- IF in QueuedVehicleDossierReceiver.invoke (line 22)
- ATTRIBUTE_ASSIGNMENT in QueuedVehicleDossierReceiver.invoke (line 23)
- ATTRIBUTE_ASSIGNMENT in QueuedVehicleDossierReceiver.__requestData (line 29)
- YIELD in QueuedVehicleDossierReceiver.__requestData (line 30)
- IF in QueuedVehicleDossierReceiver.__requestData (line 31)
- ATTRIBUTE_ASSIGNMENT in QueuedVehicleDossierReceiver.__requestData (line 35)
- IF in QueuedVehicleDossierReceiver.__requestData (line 36)
- ATTRIBUTE_ASSIGNMENT in QueuedVehicleDossierReceiver.__requestData (line 39)
- RETURN in QueuedVehicleDossierReceiver.__requestData (line 41)
- ATTRIBUTE_ASSIGNMENT in QueuedVehicleDossierReceiver.dispose (line 44)
- RETURN in QueuedVehicleDossierReceiver.dispose (line 45)

## Name references

- dependency in QueuedVehicleDossierReceiver (line 11)
- IItemsCache in QueuedVehicleDossierReceiver (line 11)
- super in QueuedVehicleDossierReceiver.__init__ (line 14)
- QueuedVehicleDossierReceiver in QueuedVehicleDossierReceiver.__init__ (line 14)
- self in QueuedVehicleDossierReceiver.__init__ (line 14)
- self in QueuedVehicleDossierReceiver.__init__ (line 15)
- False in QueuedVehicleDossierReceiver.__init__ (line 15)
- self in QueuedVehicleDossierReceiver.__init__ (line 16)
- None in QueuedVehicleDossierReceiver.__init__ (line 16)
- self in QueuedVehicleDossierReceiver.__init__ (line 17)
- self in QueuedVehicleDossierReceiver.__init__ (line 18)
- Event in QueuedVehicleDossierReceiver.__init__ (line 18)
- self in QueuedVehicleDossierReceiver.invoke (line 22)
- self in QueuedVehicleDossierReceiver.invoke (line 23)
- databaseID in QueuedVehicleDossierReceiver.invoke (line 23)
- vehicleID in QueuedVehicleDossierReceiver.invoke (line 23)
- self in QueuedVehicleDossierReceiver.invoke (line 25)
- databaseID in QueuedVehicleDossierReceiver.invoke (line 25)
- vehicleID in QueuedVehicleDossierReceiver.invoke (line 25)
- self in QueuedVehicleDossierReceiver.__requestData (line 29)
- True in QueuedVehicleDossierReceiver.__requestData (line 29)
- self in QueuedVehicleDossierReceiver.__requestData (line 30)
- int in QueuedVehicleDossierReceiver.__requestData (line 30)
- databaseID in QueuedVehicleDossierReceiver.__requestData (line 30)
- vehicleID in QueuedVehicleDossierReceiver.__requestData (line 30)
- vehDossier in QueuedVehicleDossierReceiver.__requestData (line 31)
- self in QueuedVehicleDossierReceiver.__requestData (line 32)
- databaseID in QueuedVehicleDossierReceiver.__requestData (line 32)
- vehicleID in QueuedVehicleDossierReceiver.__requestData (line 32)
- LOG_ERROR in QueuedVehicleDossierReceiver.__requestData (line 34)
- vehicleID in QueuedVehicleDossierReceiver.__requestData (line 34)
- databaseID in QueuedVehicleDossierReceiver.__requestData (line 34)
- self in QueuedVehicleDossierReceiver.__requestData (line 35)
- False in QueuedVehicleDossierReceiver.__requestData (line 35)
- self in QueuedVehicleDossierReceiver.__requestData (line 36)
- None in QueuedVehicleDossierReceiver.__requestData (line 36)
- self in QueuedVehicleDossierReceiver.__requestData (line 37)
- self in QueuedVehicleDossierReceiver.__requestData (line 38)
- self in QueuedVehicleDossierReceiver.__requestData (line 39)
- None in QueuedVehicleDossierReceiver.__requestData (line 39)
- self in QueuedVehicleDossierReceiver.__requestData (line 40)
- dbId in QueuedVehicleDossierReceiver.__requestData (line 40)
- vehId in QueuedVehicleDossierReceiver.__requestData (line 40)
- self in QueuedVehicleDossierReceiver.dispose (line 44)
- None in QueuedVehicleDossierReceiver.dispose (line 44)
