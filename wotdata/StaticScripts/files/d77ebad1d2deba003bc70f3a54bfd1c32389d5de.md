# Static script analysis

- Source: scripts/client/gui/game_control/clan_lock_controller.py
- Source type: loose
- Package: 
- SHA-1: 2091024f823230a34328b8cbfa262f82d4ab3275
- Status: **SOURCE_PARSED**
- Module: clan_lock_controller

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _UPDATE_LOCKS_PERIOD — assignment (line 11)
- ClanLockController — class (line 13)
  - Bases: IClanLockController; Notifiable
- ClanLockController.itemsCache — assignment (line 14)
- ClanLockController.__init__ — method (line 16)
  - Arguments: self
- ClanLockController.init — method (line 22)
  - Arguments: self
- ClanLockController.fini — method (line 25)
  - Arguments: self
- ClanLockController.onLobbyStarted — method (line 29)
  - Arguments: self; ctx
- ClanLockController.onAvatarBecomePlayer — method (line 35)
  - Arguments: self
- ClanLockController.onDisconnected — method (line 38)
  - Arguments: self
- ClanLockController.__stop — method (line 41)
  - Arguments: self
- ClanLockController.__updateVehicleLocks — method (line 47)
  - Arguments: self; locks
- ClanLockController.__updateGlobalLocks — method (line 52)
  - Arguments: self; locks
- ClanLockController.__notificationStartStop — method (line 56)
  - Arguments: self

## Imports and inheritance

- clan_lock_controller -> __future__ (IMPORTS, line 2)
- clan_lock_controller -> future.utils (IMPORTS, line 3)
- clan_lock_controller -> Event (IMPORTS, line 4)
- clan_lock_controller -> gui.ClientUpdateManager (IMPORTS, line 5)
- clan_lock_controller -> gui.shared.gui_items (IMPORTS, line 6)
- clan_lock_controller -> gui.shared.utils.scheduled_notifications (IMPORTS, line 7)
- clan_lock_controller -> helpers (IMPORTS, line 8)
- clan_lock_controller -> skeletons.gui.game_control (IMPORTS, line 9)
- clan_lock_controller -> skeletons.gui.shared (IMPORTS, line 10)
- clan_lock_controller.ClanLockController -> IClanLockController (INHERITS, line 13)
- clan_lock_controller.ClanLockController -> Notifiable (INHERITS, line 13)

## Function and method calls

- ClanLockController -> dependency.descriptor (line 14)
- ClanLockController.__init__ -> super().__init__ (line 17)
- ClanLockController.__init__ -> super (line 17)
- ClanLockController.__init__ -> Event.Event (line 18)
- ClanLockController.init -> self.addNotificators (line 23)
- ClanLockController.init -> PeriodicNotifier (line 23)
- ClanLockController.init -> self.onClanLockUpdate (line 23)
- ClanLockController.fini -> self.__stop (line 26)
- ClanLockController.fini -> self.clearNotification (line 27)
- ClanLockController.onLobbyStarted -> g_clientUpdateManager.addCallbacks (line 30)
- ClanLockController.onLobbyStarted -> self.__updateVehicleLocks (line 32)
- ClanLockController.onLobbyStarted -> self.__updateGlobalLocks (line 33)
- ClanLockController.onAvatarBecomePlayer -> self.__stop (line 36)
- ClanLockController.onDisconnected -> self.__stop (line 39)
- ClanLockController.__stop -> self.stopNotification (line 42)
- ClanLockController.__stop -> g_clientUpdateManager.removeObjectCallbacks (line 45)
- ClanLockController.__updateVehicleLocks -> iteritems (line 48)
- ClanLockController.__updateVehicleLocks -> value.get (line 48)
- ClanLockController.__updateVehicleLocks -> self.__notificationStartStop (line 49)
- ClanLockController.__updateGlobalLocks -> locks.get (line 53)
- ClanLockController.__updateGlobalLocks -> self.__notificationStartStop (line 54)
- ClanLockController.__notificationStartStop -> self.startNotification (line 58)
- ClanLockController.__notificationStartStop -> self.stopNotification (line 60)

## Attribute access

- dependency.descriptor [LOAD] (line 14)
- super().__init__ [LOAD] (line 17)
- self.onClanLockUpdate [STORE] (line 18)
- Event.Event [LOAD] (line 18)
- self.__lockedVehicles [STORE] (line 19)
- self.__isFullLock [STORE] (line 20)
- self.addNotificators [LOAD] (line 23)
- self.onClanLockUpdate [LOAD] (line 23)
- self.__lockedVehicles [LOAD] (line 23)
- self.__isFullLock [LOAD] (line 23)
- self.__stop [LOAD] (line 26)
- self.clearNotification [LOAD] (line 27)
- g_clientUpdateManager.addCallbacks [LOAD] (line 30)
- self.__updateVehicleLocks [LOAD] (line 30)
- self.__updateGlobalLocks [LOAD] (line 31)
- self.__updateVehicleLocks [LOAD] (line 32)
- self.itemsCache.items.stats.vehicleTypeLocks [LOAD] (line 32)
- self.itemsCache.items.stats [LOAD] (line 32)
- self.itemsCache.items [LOAD] (line 32)
- self.itemsCache [LOAD] (line 32)
- self.__updateGlobalLocks [LOAD] (line 33)
- self.itemsCache.items.stats.globalVehicleLocks [LOAD] (line 33)
- self.itemsCache.items.stats [LOAD] (line 33)
- self.itemsCache.items [LOAD] (line 33)
- self.itemsCache [LOAD] (line 33)
- self.__stop [LOAD] (line 36)
- self.__stop [LOAD] (line 39)
- self.stopNotification [LOAD] (line 42)
- self.__isFullLock [STORE] (line 43)
- self.__lockedVehicles [STORE] (line 44)
- g_clientUpdateManager.removeObjectCallbacks [LOAD] (line 45)
- self.__lockedVehicles [STORE] (line 48)
- value.get [LOAD] (line 48)
- self.__notificationStartStop [LOAD] (line 49)
- self.__isFullLock [STORE] (line 53)
- locks.get [LOAD] (line 53)
- self.__notificationStartStop [LOAD] (line 54)
- self.__isFullLock [LOAD] (line 57)
- self.__lockedVehicles [LOAD] (line 57)
- self.startNotification [LOAD] (line 58)
- self.stopNotification [LOAD] (line 60)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in ClanLockController.__init__ (line 18)
- ATTRIBUTE_ASSIGNMENT in ClanLockController.__init__ (line 19)
- ATTRIBUTE_ASSIGNMENT in ClanLockController.__init__ (line 20)
- ATTRIBUTE_ASSIGNMENT in ClanLockController.__stop (line 43)
- ATTRIBUTE_ASSIGNMENT in ClanLockController.__stop (line 44)
- ATTRIBUTE_ASSIGNMENT in ClanLockController.__updateVehicleLocks (line 48)
- RETURN in ClanLockController.__updateVehicleLocks (line 50)
- ATTRIBUTE_ASSIGNMENT in ClanLockController.__updateGlobalLocks (line 53)
- IF in ClanLockController.__notificationStartStop (line 57)

## Name references

- dependency in ClanLockController (line 14)
- IItemsCache in ClanLockController (line 14)
- super in ClanLockController.__init__ (line 17)
- ClanLockController in ClanLockController.__init__ (line 17)
- self in ClanLockController.__init__ (line 17)
- self in ClanLockController.__init__ (line 18)
- Event in ClanLockController.__init__ (line 18)
- self in ClanLockController.__init__ (line 19)
- self in ClanLockController.__init__ (line 20)
- False in ClanLockController.__init__ (line 20)
- self in ClanLockController.init (line 23)
- PeriodicNotifier in ClanLockController.init (line 23)
- _UPDATE_LOCKS_PERIOD in ClanLockController.init (line 23)
- self in ClanLockController.init (line 23)
- self in ClanLockController.init (line 23)
- self in ClanLockController.init (line 23)
- self in ClanLockController.fini (line 26)
- self in ClanLockController.fini (line 27)
- g_clientUpdateManager in ClanLockController.onLobbyStarted (line 30)
- self in ClanLockController.onLobbyStarted (line 30)
- self in ClanLockController.onLobbyStarted (line 31)
- self in ClanLockController.onLobbyStarted (line 32)
- self in ClanLockController.onLobbyStarted (line 32)
- self in ClanLockController.onLobbyStarted (line 33)
- self in ClanLockController.onLobbyStarted (line 33)
- self in ClanLockController.onAvatarBecomePlayer (line 36)
- self in ClanLockController.onDisconnected (line 39)
- self in ClanLockController.__stop (line 42)
- self in ClanLockController.__stop (line 43)
- False in ClanLockController.__stop (line 43)
- self in ClanLockController.__stop (line 44)
- g_clientUpdateManager in ClanLockController.__stop (line 45)
- self in ClanLockController.__stop (line 45)
- self in ClanLockController.__updateVehicleLocks (line 48)
- key in ClanLockController.__updateVehicleLocks (line 48)
- iteritems in ClanLockController.__updateVehicleLocks (line 48)
- locks in ClanLockController.__updateVehicleLocks (line 48)
- value in ClanLockController.__updateVehicleLocks (line 48)
- CLAN_LOCK in ClanLockController.__updateVehicleLocks (line 48)
- None in ClanLockController.__updateVehicleLocks (line 48)
- None in ClanLockController.__updateVehicleLocks (line 48)
- self in ClanLockController.__updateVehicleLocks (line 49)
- self in ClanLockController.__updateGlobalLocks (line 53)
- locks in ClanLockController.__updateGlobalLocks (line 53)
- CLAN_LOCK in ClanLockController.__updateGlobalLocks (line 53)
- False in ClanLockController.__updateGlobalLocks (line 53)
- self in ClanLockController.__updateGlobalLocks (line 54)
- self in ClanLockController.__notificationStartStop (line 57)
- self in ClanLockController.__notificationStartStop (line 57)
- self in ClanLockController.__notificationStartStop (line 58)
- self in ClanLockController.__notificationStartStop (line 60)
