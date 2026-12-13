# Static script analysis

- Source: scripts/client/gui/impl/lobby/challenges/notifications/challenges_mission_completed_notification.pyc
- Source type: loose
- Package: 
- SHA-1: c73569bb34e59d73f2a8c25223c352e5b94b8c53
- Status: **BYTECODE_DECOMPILED**
- Module: challenges_mission_completed_notification

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ChallengesMissionCompletedNotification — class (line 12)
  - Bases: NotificationBase
- ChallengesMissionCompletedNotification.__init__ — method (line 14)
  - Arguments: self; resId
- ChallengesMissionCompletedNotification.viewModel — property (line 18)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ChallengesMissionCompletedNotification.createToolTip — method (line 22)
  - Arguments: self; event
  - Decorators: Call(func=Name(id='createBackportTooltipDecorator', ctx=Load()), args=[], keywords=[], starargs=None, kwargs=None)
- ChallengesMissionCompletedNotification.createToolTipContent — method (line 26)
  - Arguments: self; event; contentID
  - Decorators: Call(func=Name(id='createTooltipContentDecorator', ctx=Load()), args=[], keywords=[], starargs=None, kwargs=None)
- ChallengesMissionCompletedNotification.getTooltipData — method (line 30)
  - Arguments: self; event
- ChallengesMissionCompletedNotification._getEvents — method (line 33)
  - Arguments: self
- ChallengesMissionCompletedNotification._getEvents.events — assignment (line 34)
- ChallengesMissionCompletedNotification._update — method (line 37)
  - Arguments: self
- ChallengesMissionCompletedNotification._update.data — assignment (line 38)
- ChallengesMissionCompletedNotification.__onClick — method (line 44)
  - Arguments: self
- ChallengesMissionCompletedNotification.__setRewards — method (line 48)
  - Arguments: self; rewardsData; model
- ChallengesMissionCompletedNotification.__setRewards.rewards — assignment (line 49)

## Imports and inheritance

- challenges_mission_completed_notification -> __future__ (IMPORTS, line 2)
- challenges_mission_completed_notification -> gui.challenges.challenges_award_manager (IMPORTS, line 3)
- challenges_mission_completed_notification -> gui.challenges.challenges_bonuses_packers (IMPORTS, line 4)
- challenges_mission_completed_notification -> gui.challenges.challenges_decorators (IMPORTS, line 5)
- challenges_mission_completed_notification -> gui.impl.gen.view_models.views.lobby.challenges.notifications.challenges_mission_completed_model (IMPORTS, line 6)
- challenges_mission_completed_notification -> gui.impl.lobby.common.view_helpers (IMPORTS, line 7)
- challenges_mission_completed_notification -> gui.impl.lobby.common.view_wrappers (IMPORTS, line 8)
- challenges_mission_completed_notification -> gui.impl.lobby.gf_notifications (IMPORTS, line 9)
- challenges_mission_completed_notification -> gui.server_events.events_dispatcher (IMPORTS, line 10)
- challenges_mission_completed_notification.ChallengesMissionCompletedNotification -> NotificationBase (INHERITS, line 12)

## Function and method calls

- ChallengesMissionCompletedNotification.__init__ -> super().__init__ (line 15)
- ChallengesMissionCompletedNotification.__init__ -> super (line 15)
- ChallengesMissionCompletedNotification.__init__ -> ChallengesMissionCompletedModel (line 15)
- ChallengesMissionCompletedNotification.viewModel -> self.getViewModel (line 20)
- ChallengesMissionCompletedNotification.createToolTip -> super().createToolTip (line 24)
- ChallengesMissionCompletedNotification.createToolTip -> super (line 24)
- ChallengesMissionCompletedNotification.createToolTipContent -> super().createToolTipContent (line 28)
- ChallengesMissionCompletedNotification.createToolTipContent -> super (line 28)
- ChallengesMissionCompletedNotification.getTooltipData -> self.__tooltipItems.get (line 31)
- ChallengesMissionCompletedNotification.getTooltipData -> event.getArgument (line 31)
- ChallengesMissionCompletedNotification._getEvents -> super()._getEvents (line 34)
- ChallengesMissionCompletedNotification._getEvents -> super (line 34)
- ChallengesMissionCompletedNotification._update -> self._getPayload (line 38)
- ChallengesMissionCompletedNotification._update -> tx.setIsPopUp (line 40)
- ChallengesMissionCompletedNotification._update -> tx.setMissionID (line 41)
- ChallengesMissionCompletedNotification._update -> data.get (line 41)
- ChallengesMissionCompletedNotification._update -> self.__setRewards (line 42)
- ChallengesMissionCompletedNotification._update -> data.get (line 42)
- ChallengesMissionCompletedNotification.__onClick -> showChallenges (line 45)
- ChallengesMissionCompletedNotification.__onClick -> self._closeNotificationCenter (line 46)
- ChallengesMissionCompletedNotification.__setRewards -> AwardsManager.composeVisibleBonuses (line 49)
- ChallengesMissionCompletedNotification.__setRewards -> packBonusModelAndTooltipData (line 52)
- ChallengesMissionCompletedNotification.__setRewards -> model.getRewards (line 52)
- ChallengesMissionCompletedNotification.__setRewards -> getChallengesBonusPacker (line 52)

## Attribute access

- super().__init__ [LOAD] (line 15)
- self.__tooltipItems [STORE] (line 16)
- self.getViewModel [LOAD] (line 20)
- super().createToolTip [LOAD] (line 24)
- super().createToolTipContent [LOAD] (line 28)
- self.__tooltipItems.get [LOAD] (line 31)
- self.__tooltipItems [LOAD] (line 31)
- event.getArgument [LOAD] (line 31)
- super()._getEvents [LOAD] (line 34)
- self.viewModel.onClick [LOAD] (line 35)
- self.viewModel [LOAD] (line 35)
- self.__onClick [LOAD] (line 35)
- self._getPayload [LOAD] (line 38)
- self.viewModel [LOAD] (line 39)
- tx.setIsPopUp [LOAD] (line 40)
- self._isPopUp [LOAD] (line 40)
- tx.setMissionID [LOAD] (line 41)
- data.get [LOAD] (line 41)
- self.__setRewards [LOAD] (line 42)
- data.get [LOAD] (line 42)
- self._closeNotificationCenter [LOAD] (line 46)
- AwardsManager.composeVisibleBonuses [LOAD] (line 49)
- model.getRewards [LOAD] (line 52)
- self.__tooltipItems [LOAD] (line 52)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in ChallengesMissionCompletedNotification.__init__ (line 16)
- RETURN in ChallengesMissionCompletedNotification.viewModel (line 20)
- RETURN in ChallengesMissionCompletedNotification.createToolTip (line 24)
- RETURN in ChallengesMissionCompletedNotification.createToolTipContent (line 28)
- RETURN in ChallengesMissionCompletedNotification.getTooltipData (line 31)
- RETURN in ChallengesMissionCompletedNotification._getEvents (line 35)
- WITH in ChallengesMissionCompletedNotification._update (line 39)
- IF in ChallengesMissionCompletedNotification.__setRewards (line 50)
- RETURN in ChallengesMissionCompletedNotification.__setRewards (line 51)

## Name references

- super in ChallengesMissionCompletedNotification.__init__ (line 15)
- ChallengesMissionCompletedNotification in ChallengesMissionCompletedNotification.__init__ (line 15)
- self in ChallengesMissionCompletedNotification.__init__ (line 15)
- resId in ChallengesMissionCompletedNotification.__init__ (line 15)
- ChallengesMissionCompletedModel in ChallengesMissionCompletedNotification.__init__ (line 15)
- args in ChallengesMissionCompletedNotification.__init__ (line 15)
- kwargs in ChallengesMissionCompletedNotification.__init__ (line 15)
- self in ChallengesMissionCompletedNotification.__init__ (line 16)
- self in ChallengesMissionCompletedNotification.viewModel (line 20)
- super in ChallengesMissionCompletedNotification.createToolTip (line 24)
- ChallengesMissionCompletedNotification in ChallengesMissionCompletedNotification.createToolTip (line 24)
- self in ChallengesMissionCompletedNotification.createToolTip (line 24)
- event in ChallengesMissionCompletedNotification.createToolTip (line 24)
- super in ChallengesMissionCompletedNotification.createToolTipContent (line 28)
- ChallengesMissionCompletedNotification in ChallengesMissionCompletedNotification.createToolTipContent (line 28)
- self in ChallengesMissionCompletedNotification.createToolTipContent (line 28)
- event in ChallengesMissionCompletedNotification.createToolTipContent (line 28)
- contentID in ChallengesMissionCompletedNotification.createToolTipContent (line 28)
- self in ChallengesMissionCompletedNotification.getTooltipData (line 31)
- event in ChallengesMissionCompletedNotification.getTooltipData (line 31)
- super in ChallengesMissionCompletedNotification._getEvents (line 34)
- ChallengesMissionCompletedNotification in ChallengesMissionCompletedNotification._getEvents (line 34)
- self in ChallengesMissionCompletedNotification._getEvents (line 34)
- events in ChallengesMissionCompletedNotification._getEvents (line 35)
- self in ChallengesMissionCompletedNotification._getEvents (line 35)
- self in ChallengesMissionCompletedNotification._getEvents (line 35)
- self in ChallengesMissionCompletedNotification._update (line 38)
- self in ChallengesMissionCompletedNotification._update (line 39)
- tx in ChallengesMissionCompletedNotification._update (line 40)
- self in ChallengesMissionCompletedNotification._update (line 40)
- tx in ChallengesMissionCompletedNotification._update (line 41)
- data in ChallengesMissionCompletedNotification._update (line 41)
- self in ChallengesMissionCompletedNotification._update (line 42)
- data in ChallengesMissionCompletedNotification._update (line 42)
- tx in ChallengesMissionCompletedNotification._update (line 42)
- showChallenges in ChallengesMissionCompletedNotification.__onClick (line 45)
- self in ChallengesMissionCompletedNotification.__onClick (line 46)
- AwardsManager in ChallengesMissionCompletedNotification.__setRewards (line 49)
- rewardsData in ChallengesMissionCompletedNotification.__setRewards (line 49)
- True in ChallengesMissionCompletedNotification.__setRewards (line 49)
- rewards in ChallengesMissionCompletedNotification.__setRewards (line 50)
- packBonusModelAndTooltipData in ChallengesMissionCompletedNotification.__setRewards (line 52)
- rewards in ChallengesMissionCompletedNotification.__setRewards (line 52)
- model in ChallengesMissionCompletedNotification.__setRewards (line 52)
- self in ChallengesMissionCompletedNotification.__setRewards (line 52)
- getChallengesBonusPacker in ChallengesMissionCompletedNotification.__setRewards (line 52)
