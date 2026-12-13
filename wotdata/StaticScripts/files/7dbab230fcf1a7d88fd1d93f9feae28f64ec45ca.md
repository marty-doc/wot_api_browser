# Static script analysis

- Source: scripts/client/gui/impl/lobby/challenges/notifications/challenges_start_notification.pyc
- Source type: loose
- Package: 
- SHA-1: cafca749730ad9f48f5bc0ec6d8dc7240b31145f
- Status: **BYTECODE_DECOMPILED**
- Module: challenges_start_notification

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ChallengesStartNotification — class (line 7)
  - Bases: NotificationBase
- ChallengesStartNotification.__init__ — method (line 9)
  - Arguments: self; resId
- ChallengesStartNotification.viewModel — property (line 12)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ChallengesStartNotification._getEvents — method (line 16)
  - Arguments: self
- ChallengesStartNotification._getEvents.events — assignment (line 17)
- ChallengesStartNotification._update — method (line 20)
  - Arguments: self
- ChallengesStartNotification._update.data — assignment (line 21)
- ChallengesStartNotification.__onClick — method (line 26)
  - Arguments: self

## Imports and inheritance

- challenges_start_notification -> __future__ (IMPORTS, line 2)
- challenges_start_notification -> gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_start_model (IMPORTS, line 3)
- challenges_start_notification -> gui.impl.lobby.gf_notifications (IMPORTS, line 4)
- challenges_start_notification -> gui.server_events.events_dispatcher (IMPORTS, line 5)
- challenges_start_notification.ChallengesStartNotification -> NotificationBase (INHERITS, line 7)

## Function and method calls

- ChallengesStartNotification.__init__ -> super().__init__ (line 10)
- ChallengesStartNotification.__init__ -> super (line 10)
- ChallengesStartNotification.__init__ -> ChallengesStartModel (line 10)
- ChallengesStartNotification.viewModel -> self.getViewModel (line 14)
- ChallengesStartNotification._getEvents -> super()._getEvents (line 17)
- ChallengesStartNotification._getEvents -> super (line 17)
- ChallengesStartNotification._update -> self._getPayload (line 21)
- ChallengesStartNotification._update -> tx.setIsPopUp (line 23)
- ChallengesStartNotification._update -> tx.setFirst (line 24)
- ChallengesStartNotification._update -> data.get (line 24)
- ChallengesStartNotification.__onClick -> showChallenges (line 27)
- ChallengesStartNotification.__onClick -> self._closeNotificationCenter (line 28)

## Attribute access

- super().__init__ [LOAD] (line 10)
- self.getViewModel [LOAD] (line 14)
- super()._getEvents [LOAD] (line 17)
- self.viewModel.onClick [LOAD] (line 18)
- self.viewModel [LOAD] (line 18)
- self.__onClick [LOAD] (line 18)
- self._getPayload [LOAD] (line 21)
- self.viewModel [LOAD] (line 22)
- tx.setIsPopUp [LOAD] (line 23)
- self._isPopUp [LOAD] (line 23)
- tx.setFirst [LOAD] (line 24)
- data.get [LOAD] (line 24)
- self._closeNotificationCenter [LOAD] (line 28)

## Control flow and exception handling

- RETURN in ChallengesStartNotification.viewModel (line 14)
- RETURN in ChallengesStartNotification._getEvents (line 18)
- WITH in ChallengesStartNotification._update (line 22)

## Name references

- super in ChallengesStartNotification.__init__ (line 10)
- ChallengesStartNotification in ChallengesStartNotification.__init__ (line 10)
- self in ChallengesStartNotification.__init__ (line 10)
- resId in ChallengesStartNotification.__init__ (line 10)
- ChallengesStartModel in ChallengesStartNotification.__init__ (line 10)
- args in ChallengesStartNotification.__init__ (line 10)
- kwargs in ChallengesStartNotification.__init__ (line 10)
- self in ChallengesStartNotification.viewModel (line 14)
- super in ChallengesStartNotification._getEvents (line 17)
- ChallengesStartNotification in ChallengesStartNotification._getEvents (line 17)
- self in ChallengesStartNotification._getEvents (line 17)
- events in ChallengesStartNotification._getEvents (line 18)
- self in ChallengesStartNotification._getEvents (line 18)
- self in ChallengesStartNotification._getEvents (line 18)
- self in ChallengesStartNotification._update (line 21)
- self in ChallengesStartNotification._update (line 22)
- tx in ChallengesStartNotification._update (line 23)
- self in ChallengesStartNotification._update (line 23)
- tx in ChallengesStartNotification._update (line 24)
- data in ChallengesStartNotification._update (line 24)
- False in ChallengesStartNotification._update (line 24)
- showChallenges in ChallengesStartNotification.__onClick (line 27)
- self in ChallengesStartNotification.__onClick (line 28)
