# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_notification.pyc
- Source type: loose
- Package: 
- SHA-1: 28f1025ecb94d157364c07514a84d0cf3fa804e0
- Status: **BYTECODE_DECOMPILED**
- Module: ho_notification

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _isRandomPrbActive — function (line 13)
  - Arguments: prbEntity
- HONotification — class (line 20)
  - Bases: NotificationBase; IPrbListener
- HONotification._hoController — assignment (line 21)
- HONotification.__hangarSwitchController — assignment (line 22)
- HONotification._gfNotificationController — assignment (line 23)
- HONotification.__friendController — assignment (line 24)
- HONotification.currentHangarAcceptable — property (line 26)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- HONotification._onLoading — method (line 30)
  - Arguments: self
- HONotification._finalize — method (line 34)
  - Arguments: self
- HONotification._update — method (line 38)
  - Arguments: self
- HONotification._navigateToNy — method (line 41)
  - Arguments: self; objectName; executeBeforeSwitch
  - Defaults: Name(id='None', ctx=Load())
- HONotification._navigateToNy.action — assignment (line 43)
- HONotification._canShowStyle — method (line 49)
  - Arguments: self
- HONotification._showStylePreview — method (line 52)
  - Arguments: self; style
- HONotification._showStylePreview.action — assignment (line 54)

## Imports and inheritance

- ho_notification -> __future__ (IMPORTS, line 2)
- ho_notification -> CurrentVehicle (IMPORTS, line 3)
- ho_notification -> constants (IMPORTS, line 4)
- ho_notification -> gui.impl.lobby.gf_notifications.notification_base (IMPORTS, line 5)
- ho_notification -> gui.prb_control.entities.base.listener (IMPORTS, line 6)
- ho_notification -> gui.prb_control.settings (IMPORTS, line 7)
- ho_notification -> helpers (IMPORTS, line 8)
- ho_notification -> holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils (IMPORTS, line 9)
- ho_notification -> holiday_ops.skeletons.game_control (IMPORTS, line 10)
- ho_notification -> skeletons.gui.game_control (IMPORTS, line 11)
- ho_notification.HONotification -> NotificationBase (INHERITS, line 20)
- ho_notification.HONotification -> IPrbListener (INHERITS, line 20)

## Function and method calls

- _isRandomPrbActive -> bool (line 17)
- _isRandomPrbActive -> prbEntity.getModeFlags (line 17)
- HONotification -> dependency.descriptor (line 21)
- HONotification -> dependency.descriptor (line 22)
- HONotification -> dependency.descriptor (line 23)
- HONotification -> dependency.descriptor (line 24)
- HONotification.currentHangarAcceptable -> _isRandomPrbActive (line 28)
- HONotification._onLoading -> super()._onLoading (line 31)
- HONotification._onLoading -> super (line 31)
- HONotification._finalize -> super()._finalize (line 36)
- HONotification._finalize -> super (line 36)
- HONotification._navigateToNy -> self._canNavigate (line 42)
- HONotification._navigateToNy -> createNavigationAction (line 43)
- HONotification._navigateToNy -> action (line 45)
- HONotification._navigateToNy -> self._gfNotificationController.selectRandomBattle (line 47)
- HONotification._canShowStyle -> g_currentPreviewVehicle.isPresent (line 50)
- HONotification._showStylePreview -> self._canNavigate (line 53)
- HONotification._showStylePreview -> createStylePreviewAction (line 54)
- HONotification._showStylePreview -> self.__friendController.leaveFriendHangar (line 57)
- HONotification._showStylePreview -> action (line 58)
- HONotification._showStylePreview -> self._gfNotificationController.selectRandomBattle (line 60)

## Attribute access

- prbEntity.getModeFlags [LOAD] (line 17)
- FUNCTIONAL_FLAG.RANDOM [LOAD] (line 17)
- dependency.descriptor [LOAD] (line 21)
- dependency.descriptor [LOAD] (line 22)
- dependency.descriptor [LOAD] (line 23)
- dependency.descriptor [LOAD] (line 24)
- self.__hangarSwitchController.currentSceneName [LOAD] (line 28)
- self.__hangarSwitchController [LOAD] (line 28)
- self.prbEntity [LOAD] (line 28)
- super()._onLoading [LOAD] (line 31)
- self._gfNotificationController.onBattleQueueStateUpdated [STORE] (line 32)
- self._gfNotificationController [LOAD] (line 32)
- self._update [LOAD] (line 32)
- self._gfNotificationController.onBattleQueueStateUpdated [STORE] (line 35)
- self._gfNotificationController [LOAD] (line 35)
- self._update [LOAD] (line 35)
- super()._finalize [LOAD] (line 36)
- self._canNavigate [LOAD] (line 42)
- self.currentHangarAcceptable [LOAD] (line 44)
- self._gfNotificationController.selectRandomBattle [LOAD] (line 47)
- self._gfNotificationController [LOAD] (line 47)
- g_currentPreviewVehicle.isPresent [LOAD] (line 50)
- self._canNavigate [LOAD] (line 53)
- self.currentHangarAcceptable [LOAD] (line 55)
- self.__friendController.isInFriendHangar [LOAD] (line 56)
- self.__friendController [LOAD] (line 56)
- self.__friendController.leaveFriendHangar [LOAD] (line 57)
- self.__friendController [LOAD] (line 57)
- self._gfNotificationController.selectRandomBattle [LOAD] (line 60)
- self._gfNotificationController [LOAD] (line 60)

## Control flow and exception handling

- IF in _isRandomPrbActive (line 14)
- RETURN in _isRandomPrbActive (line 15)
- RETURN in _isRandomPrbActive (line 17)
- RETURN in HONotification.currentHangarAcceptable (line 28)
- AUGMENTED_ASSIGNMENT in HONotification._onLoading (line 32)
- AUGMENTED_ASSIGNMENT in HONotification._finalize (line 35)
- IF in HONotification._navigateToNy (line 42)
- IF in HONotification._navigateToNy (line 44)
- RETURN in HONotification._canShowStyle (line 50)
- IF in HONotification._showStylePreview (line 53)
- IF in HONotification._showStylePreview (line 55)
- IF in HONotification._showStylePreview (line 56)

## Name references

- prbEntity in _isRandomPrbActive (line 14)
- None in _isRandomPrbActive (line 14)
- False in _isRandomPrbActive (line 15)
- bool in _isRandomPrbActive (line 17)
- prbEntity in _isRandomPrbActive (line 17)
- FUNCTIONAL_FLAG in _isRandomPrbActive (line 17)
- dependency in HONotification (line 21)
- IHolidayOpsController in HONotification (line 21)
- dependency in HONotification (line 22)
- IHangarSpaceSwitchController in HONotification (line 22)
- dependency in HONotification (line 23)
- IGFNotificationsController in HONotification (line 23)
- dependency in HONotification (line 24)
- IFriendServiceController in HONotification (line 24)
- self in HONotification.currentHangarAcceptable (line 28)
- DEFAULT_HANGAR_SCENE in HONotification.currentHangarAcceptable (line 28)
- _isRandomPrbActive in HONotification.currentHangarAcceptable (line 28)
- self in HONotification.currentHangarAcceptable (line 28)
- super in HONotification._onLoading (line 31)
- HONotification in HONotification._onLoading (line 31)
- self in HONotification._onLoading (line 31)
- args in HONotification._onLoading (line 31)
- kwargs in HONotification._onLoading (line 31)
- self in HONotification._onLoading (line 32)
- self in HONotification._onLoading (line 32)
- self in HONotification._finalize (line 35)
- self in HONotification._finalize (line 35)
- super in HONotification._finalize (line 36)
- HONotification in HONotification._finalize (line 36)
- self in HONotification._finalize (line 36)
- self in HONotification._navigateToNy (line 42)
- createNavigationAction in HONotification._navigateToNy (line 43)
- objectName in HONotification._navigateToNy (line 43)
- executeBeforeSwitch in HONotification._navigateToNy (line 43)
- self in HONotification._navigateToNy (line 44)
- action in HONotification._navigateToNy (line 45)
- self in HONotification._navigateToNy (line 47)
- action in HONotification._navigateToNy (line 47)
- g_currentPreviewVehicle in HONotification._canShowStyle (line 50)
- self in HONotification._showStylePreview (line 53)
- createStylePreviewAction in HONotification._showStylePreview (line 54)
- style in HONotification._showStylePreview (line 54)
- self in HONotification._showStylePreview (line 55)
- self in HONotification._showStylePreview (line 56)
- self in HONotification._showStylePreview (line 57)
- action in HONotification._showStylePreview (line 58)
- self in HONotification._showStylePreview (line 60)
- action in HONotification._showStylePreview (line 60)
